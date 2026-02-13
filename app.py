import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_mail import Mail, Message
from flask_migrate import Migrate
from werkzeug.utils import secure_filename
from datetime import datetime
import secrets

from config import config
from models import db, User, Vendor, Product, CartItem, Address, Order, OrderItem
from forms import RegistrationForm, LoginForm, ProductForm, AddressForm, CheckoutForm

# -------------------------------------------------
# APP SETUP
# -------------------------------------------------
def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Initialize extensions
    db.init_app(app)
    migrate = Migrate(app, db)
    mail = Mail(app)
    
    # Login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create tables
    with app.app_context():
        db.create_all()
        create_default_admin()
    
    return app

def create_default_admin():
    """Create default admin user if not exists"""
    admin = User.query.filter_by(email='admin@sweetmart.com').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@sweetmart.com',
            full_name='Admin User',
            role='admin'
        )
        admin.set_password('admin123')  # Change this in production!
        db.session.add(admin)
        db.session.commit()

app = create_app(os.getenv('FLASK_ENV', 'development'))

# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def save_uploaded_file(file):
    """Save uploaded file and return path"""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid conflicts
        filename = f"{secrets.token_hex(8)}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        return filepath.replace("\\", "/")
    return None

def send_order_email(order):
    """Send order confirmation email"""
    try:
        msg = Message(
            f'Order Confirmation - {order.order_number}',
            recipients=[order.customer.email]
        )
        msg.body = f"""
        Dear {order.delivery_name},
        
        Your order has been confirmed!
        
        Order Number: {order.order_number}
        Total Amount: ₹{order.total_amount}
        Status: {order.status}
        
        Thank you for shopping with SweetMart!
        """
        mail.send(msg)
    except Exception as e:
        app.logger.error(f"Failed to send email: {e}")

# -------------------------------------------------
# AUTHENTICATION ROUTES
# -------------------------------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            full_name=form.full_name.data,
            phone=form.phone.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            if not user.is_active:
                flash('Your account has been deactivated.', 'danger')
                return redirect(url_for('login'))
            
            login_user(user, remember=form.remember_me.data)
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

# -------------------------------------------------
# PUBLIC ROUTES
# -------------------------------------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shop')
def shop():
    mode = request.args.get('mode', 'retail')
    vendor_slug = request.args.get('vendor')
    
    query = Product.query.filter_by(is_active=True)
    
    if vendor_slug:
        vendor = Vendor.query.filter_by(slug=vendor_slug).first_or_404()
        query = query.filter_by(vendor_id=vendor.id)
    
    products = query.all()
    return render_template('shop.html', Items=products, mode=mode)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

# -------------------------------------------------
# CART ROUTES
# -------------------------------------------------
@app.route('/cart')
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.get_subtotal() for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/cart/add/<int:product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    quantity = int(request.form.get('quantity', 1))
    
    # Check if item already in cart
    cart_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=product_id,
            quantity=quantity
        )
        db.session.add(cart_item)
    
    db.session.commit()
    flash(f'{product.name} added to cart!', 'success')
    return redirect(url_for('shop'))

@app.route('/cart/update/<int:item_id>', methods=['POST'])
@login_required
def update_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('cart'))
    
    quantity = int(request.form.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        db.session.commit()
        flash('Cart updated!', 'success')
    else:
        db.session.delete(cart_item)
        db.session.commit()
        flash('Item removed from cart.', 'info')
    
    return redirect(url_for('cart'))

@app.route('/cart/remove/<int:item_id>', methods=['POST'])
@login_required
def remove_from_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('cart'))
    
    db.session.delete(cart_item)
    db.session.commit()
    flash('Item removed from cart.', 'info')
    return redirect(url_for('cart'))

# -------------------------------------------------
# CHECKOUT & ORDERS
# -------------------------------------------------
@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    if not cart_items:
        flash('Your cart is empty.', 'warning')
        return redirect(url_for('shop'))
    
    form = CheckoutForm()
    addresses = Address.query.filter_by(user_id=current_user.id).all()
    form.address_id.choices = [(a.id, f"{a.full_name} - {a.city}") for a in addresses]
    
    if form.validate_on_submit():
        address = Address.query.get(form.address_id.data)
        
        # Calculate totals
        subtotal = sum(item.get_subtotal() for item in cart_items)
        tax_amount = subtotal * 0.05  # 5% tax
        delivery_charge = 50 if subtotal < 500 else 0
        total_amount = subtotal + tax_amount + delivery_charge
        
        # Create order
        order = Order(
            order_number=Order.generate_order_number(),
            user_id=current_user.id,
            delivery_name=address.full_name,
            delivery_phone=address.phone,
            delivery_address=f"{address.address_line1}, {address.address_line2 or ''}",
            delivery_city=address.city,
            delivery_pincode=address.pincode,
            latitude=address.latitude,
            longitude=address.longitude,
            subtotal=subtotal,
            tax_amount=tax_amount,
            delivery_charge=delivery_charge,
            total_amount=total_amount,
            payment_method=form.payment_method.data,
            remarks=form.remarks.data,
            status='confirmed' if form.payment_method.data == 'cod' else 'pending'
        )
        db.session.add(order)
        
        # Create order items
        for cart_item in cart_items:
            order_item = OrderItem(
                order=order,
                product_id=cart_item.product_id,
                product_name=cart_item.product.name,
                quantity=cart_item.quantity,
                unit_price=cart_item.product.get_price(cart_item.quantity),
                subtotal=cart_item.get_subtotal()
            )
            db.session.add(order_item)
        
        # Clear cart
        CartItem.query.filter_by(user_id=current_user.id).delete()
        db.session.commit()
        
        # Send confirmation email
        send_order_email(order)
        
        flash(f'Order placed successfully! Order number: {order.order_number}', 'success')
        return redirect(url_for('order_detail', order_id='order.id'))
    
    subtotal = sum(item.get_subtotal() for item in cart_items)
    return render_template('checkout.html', form=form, cart_items=cart_items, subtotal=subtotal)

@app.route('/orders')
@login_required
def orders():
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('orders.html', orders=user_orders)

@app.route('/order/<int:order_id>')
@login_required
def order_detail(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id and current_user.role not in ['admin', 'vendor']:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('orders'))
    
    return render_template('order_detail.html', order=order)

# -------------------------------------------------
# ADDRESS MANAGEMENT
# -------------------------------------------------
@app.route('/addresses')
@login_required
def addresses():
    user_addresses = Address.query.filter_by(user_id=current_user.id).all()
    return render_template('addresses.html', addresses=user_addresses)

@app.route('/address/add', methods=['GET', 'POST'])
@login_required
def add_address():
    form = AddressForm()
    if form.validate_on_submit():
        address = Address(
            user_id=current_user.id,
            full_name=form.full_name.data,
            phone=form.phone.data,
            address_line1=form.address_line1.data,
            address_line2=form.address_line2.data,
            city=form.city.data,
            state=form.state.data,
            pincode=form.pincode.data,
            is_default=form.is_default.data
        )
        
        if form.is_default.data:
            Address.query.filter_by(user_id=current_user.id, is_default=True).update({'is_default': False})
        
        db.session.add(address)
        db.session.commit()
        flash('Address added successfully!', 'success')
        return redirect(url_for('addresses'))
    
    return render_template('address_form.html', form=form, title='Add Address')

# -------------------------------------------------
# ADMIN ROUTES
# -------------------------------------------------
@app.route('/admin')
@login_required
def admin_dashboard():
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    # Statistics
    total_orders = Order.query.count()
    total_products = Product.query.count()
    total_revenue = db.session.query(db.func.sum(Order.total_amount)).filter_by(payment_status='paid').scalar() or 0
    pending_orders = Order.query.filter_by(status='pending').count()
    
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(10).all()
    
    return render_template('admin_dashboard.html',
                         total_orders=total_orders,
                         total_products=total_products,
                         total_revenue=total_revenue,
                         pending_orders=pending_orders,
                         recent_orders=recent_orders)

@app.route('/admin/products')
@login_required
def admin_products():
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    products = Product.query.order_by(Product.created_at.desc()).all()
    return render_template('admin_products.html', products=products)

@app.route('/admin/product/add', methods=['GET', 'POST'])
@login_required
def admin_add_product():
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    form = ProductForm()
    if form.validate_on_submit():
        image_path = None
        if form.image.data:
            image_path = save_uploaded_file(form.image.data)
        
        product = Product(
            name=form.name.data,
            description=form.description.data,
            sku=form.sku.data or f"SKU{secrets.token_hex(4).upper()}",
            retail_price=form.retail_price.data,
            mode=form.mode.data,
            bulk_min_qty=form.bulk_min_qty.data,
            bulk_discount_percent=form.bulk_discount_percent.data,
            stock_quantity=form.stock_quantity.data or 0,
            image_url=image_path,
            featured=form.featured.data,
            vendor_id=current_user.vendor_id if current_user.role == 'vendor' else None
        )
        
        db.session.add(product)
        db.session.commit()
        flash('Product added successfully!', 'success')
        return redirect(url_for('admin_products'))
    
    return render_template('admin_product_form.html', form=form, title='Add Product')

@app.route('/admin/product/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
def admin_edit_product(product_id):
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    product = Product.query.get_or_404(product_id)
    form = ProductForm(obj=product)
    
    if form.validate_on_submit():
        product.name = form.name.data
        product.description = form.description.data
        product.retail_price = form.retail_price.data
        product.mode = form.mode.data
        product.bulk_min_qty = form.bulk_min_qty.data
        product.bulk_discount_percent = form.bulk_discount_percent.data
        product.stock_quantity = form.stock_quantity.data
        product.featured = form.featured.data
        
        if form.image.data:
            image_path = save_uploaded_file(form.image.data)
            if image_path:
                product.image_url = image_path
        
        db.session.commit()
        flash('Product updated successfully!', 'success')
        return redirect(url_for('admin_products'))
    
    return render_template('admin_product_form.html', form=form, title='Edit Product', product=product)

@app.route('/admin/product/delete/<int:product_id>', methods=['POST'])
@login_required
def admin_delete_product(product_id):
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    product = Product.query.get_or_404(product_id)
    
    # Delete image file
    if product.image_url and os.path.exists(product.image_url):
        try:
            os.remove(product.image_url)
        except:
            pass
    
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully!', 'success')
    return redirect(url_for('admin_products'))

@app.route('/admin/orders')
@login_required
def admin_orders():
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin_orders.html', orders=orders)

@app.route('/admin/order/<int:order_id>/update-status', methods=['POST'])
@login_required
def admin_update_order_status(order_id):
    if current_user.role not in ['admin', 'vendor']:
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_orders'))
    
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    
    if new_status in ['pending', 'confirmed', 'processing', 'shipped', 'delivered', 'cancelled']:
        order.status = new_status
        db.session.commit()
        flash(f'Order status updated to {new_status}!', 'success')
    
    return redirect(url_for('admin_orders'))

# -------------------------------------------------
# API ENDPOINTS
# -------------------------------------------------
@app.route('/api/products')
def api_products():
    products = Product.query.filter_by(is_active=True).all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'price': p.retail_price,
        'mode': p.mode,
        'image_url': p.image_url
    } for p in products])

@app.route('/api/cart/count')
@login_required
def api_cart_count():
    count = CartItem.query.filter_by(user_id=current_user.id).count()
    return jsonify({'count': count})

# -------------------------------------------------
# ERROR HANDLERS
# -------------------------------------------------
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

# -------------------------------------------------
# RUN
# -------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)

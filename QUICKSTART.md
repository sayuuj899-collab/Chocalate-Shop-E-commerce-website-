# SweetMart Quick Start Guide

Get your SaaS e-commerce platform running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

## Installation

### Method 1: Automated Setup (Recommended)

```bash
# Run the setup script
python setup.py
```

This will:
- Create .env file with secure keys
- Install all dependencies
- Create necessary directories
- Initialize the database
- Create default admin user

### Method 2: Manual Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create environment file
copy .env.example .env
# Edit .env and set SECRET_KEY

# 3. Run the application
python app.py
```

## First Run

1. Start the application:
   ```bash
   python app.py
   ```

2. Open your browser and visit:
   ```
   http://localhost:5000
   ```

3. Login with default admin credentials:
   - Email: `admin@sweetmart.com`
   - Password: `admin123`
   - **⚠️ Change this immediately!**

## Quick Tour

### For Customers

1. **Register**: Click "Register" and create an account
2. **Browse**: Visit the shop to see products
3. **Add to Cart**: Click "Add to Cart" on products you like
4. **Checkout**: Go to cart and proceed to checkout
5. **Add Address**: Add your delivery address
6. **Place Order**: Complete your order

### For Admins

1. **Login**: Use admin credentials
2. **Dashboard**: View statistics at `/admin`
3. **Add Products**: Go to "Manage Products" → "Add New Product"
4. **Manage Orders**: View and update order status
5. **View Analytics**: Check revenue and order metrics

## Key Features

### Customer Features
- User registration and login
- Product browsing (retail/bulk modes)
- Shopping cart
- Multiple delivery addresses
- Order tracking
- Order history

### Admin Features
- Product management (CRUD)
- Order management
- Status updates
- Analytics dashboard
- User management

### Business Features
- Retail and bulk pricing
- Automatic bulk discounts
- Stock management
- Multiple payment methods (COD, Stripe, Razorpay)
- Email notifications
- Tax calculation
- Delivery charges

## Configuration

### Email Setup (Optional)

Edit `.env`:
```env
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

For Gmail:
1. Enable 2-factor authentication
2. Generate app-specific password
3. Use that password in .env

### Payment Gateway Setup (Optional)

#### Stripe
1. Get API keys from https://stripe.com
2. Add to `.env`:
   ```env
   STRIPE_PUBLIC_KEY=pk_test_...
   STRIPE_SECRET_KEY=sk_test_...
   ```

#### Razorpay
1. Get API keys from https://razorpay.com
2. Add to `.env`:
   ```env
   RAZORPAY_KEY_ID=rzp_test_...
   RAZORPAY_KEY_SECRET=...
   ```

## Common Tasks

### Add a Product

1. Login as admin
2. Go to `/admin/products`
3. Click "Add New Product"
4. Fill in details:
   - Name
   - Price
   - Mode (Retail/Bulk/Both)
   - Stock quantity
   - Upload image
5. Click "Save Product"

### Process an Order

1. Go to `/admin/orders`
2. Find the order
3. Update status dropdown:
   - Pending → Confirmed
   - Confirmed → Processing
   - Processing → Shipped
   - Shipped → Delivered
4. Status updates automatically

### Change Admin Password

1. Login as admin
2. Go to user profile (future feature)
3. Or manually update in database:
   ```python
   from app import app, db
   from models import User
   
   with app.app_context():
       admin = User.query.filter_by(email='admin@sweetmart.com').first()
       admin.set_password('new_secure_password')
       db.session.commit()
   ```

## Testing

### Test User Flow

1. Register new user
2. Browse products
3. Add items to cart
4. Add delivery address
5. Place order with COD
6. Check order status

### Test Admin Flow

1. Login as admin
2. Add new product
3. View dashboard statistics
4. Update order status
5. View order details

## Troubleshooting

### Port Already in Use
```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

### Database Locked
```bash
# Delete database and recreate
del sweetmart.db
python setup.py
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Images Not Showing
- Check `static/uploads` directory exists
- Verify file permissions
- Check image paths in database

## Next Steps

### Development
- Customize templates in `templates/`
- Modify styles in template `<style>` tags
- Add new features in `app.py`
- Extend models in `models.py`

### Production
- Read `DEPLOYMENT.md` for production setup
- Use PostgreSQL instead of SQLite
- Set up proper email server
- Configure payment gateways
- Enable HTTPS
- Set up monitoring

### Customization
- Change colors in templates
- Add your logo
- Customize email templates
- Add more product fields
- Implement reviews system

## API Usage

### Get Products
```bash
curl http://localhost:5000/api/products
```

### Get Cart Count (requires login)
```bash
curl http://localhost:5000/api/cart/count \
  -H "Cookie: session=..."
```

See `API_DOCUMENTATION.md` for complete API reference.

## File Structure

```
sweetmart/
├── app.py              # Main application
├── models.py           # Database models
├── forms.py            # Form definitions
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── setup.py           # Setup script
├── templates/         # HTML templates
├── static/           # Static files
│   └── uploads/      # Product images
└── sweetmart.db      # SQLite database
```

## Support

### Documentation
- `README.md` - Full documentation
- `API_DOCUMENTATION.md` - API reference
- `DEPLOYMENT.md` - Production deployment

### Help
- Check logs for errors
- Review configuration
- Test with default setup
- Contact support

## Tips

1. **Start Simple**: Use default settings first
2. **Test Locally**: Verify everything works before deploying
3. **Backup Data**: Regular database backups
4. **Monitor Logs**: Check for errors regularly
5. **Update Regularly**: Keep dependencies updated
6. **Secure Passwords**: Use strong passwords
7. **Enable HTTPS**: Always use SSL in production
8. **Test Payments**: Use test mode for payment gateways
9. **Optimize Images**: Compress product images
10. **Cache Static Files**: Use CDN for better performance

## What's Next?

After getting familiar with the basics:

1. **Customize Design**: Modify templates and styles
2. **Add Features**: Implement wishlists, reviews, etc.
3. **Integrate Analytics**: Add Google Analytics
4. **Set Up Email**: Configure transactional emails
5. **Enable Payments**: Set up payment gateways
6. **Deploy**: Move to production server
7. **Market**: Start promoting your store
8. **Scale**: Optimize for more traffic

## Success Checklist

- [ ] Application runs successfully
- [ ] Can register new user
- [ ] Can login as admin
- [ ] Can add products
- [ ] Can browse shop
- [ ] Can add to cart
- [ ] Can place order
- [ ] Can view order history
- [ ] Admin dashboard works
- [ ] Order status updates work

## Congratulations! 🎉

You now have a fully functional SaaS e-commerce platform!

Start adding products and taking orders. Good luck with your sweet shop business!

---

Need help? Check the documentation or contact support.

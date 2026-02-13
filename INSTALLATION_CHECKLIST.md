# SweetMart Installation Checklist

Use this checklist to verify your installation is complete and working.

## ✅ Pre-Installation

- [ ] Python 3.8+ installed
- [ ] pip installed
- [ ] Git installed (optional)
- [ ] Text editor/IDE ready

## ✅ Installation Steps

### Step 1: Get the Code
- [ ] Downloaded/cloned the repository
- [ ] Navigated to project directory
- [ ] Verified all files present

### Step 2: Setup Environment
- [ ] Ran `python setup.py` OR
- [ ] Manually created `.env` file
- [ ] Verified `.env` has SECRET_KEY

### Step 3: Install Dependencies
- [ ] Ran `pip install -r requirements.txt`
- [ ] No error messages
- [ ] All packages installed successfully

### Step 4: Database Setup
- [ ] Database file created (`sweetmart.db`)
- [ ] Tables created successfully
- [ ] Default admin user created

### Step 5: Directory Structure
- [ ] `static/uploads/` directory exists
- [ ] All template files present
- [ ] Configuration files in place

## ✅ First Run

### Start Application
- [ ] Ran `python app.py`
- [ ] No error messages
- [ ] Server started on port 5000
- [ ] Can access http://localhost:5000

### Test Landing Page
- [ ] Landing page loads
- [ ] Navigation menu visible
- [ ] "Retail Shopping" card visible
- [ ] "Bulk Orders" card visible
- [ ] No console errors

## ✅ Authentication Tests

### Admin Login
- [ ] Navigate to `/login`
- [ ] Login with admin@sweetmart.com / admin123
- [ ] Successfully logged in
- [ ] Redirected to home page
- [ ] "Admin" link visible in navigation

### User Registration
- [ ] Navigate to `/register`
- [ ] Fill registration form
- [ ] Submit successfully
- [ ] Redirected to login
- [ ] Can login with new account

### Logout
- [ ] Click logout
- [ ] Successfully logged out
- [ ] Redirected to home
- [ ] Login link visible again

## ✅ Product Management Tests

### Add Product (Admin)
- [ ] Login as admin
- [ ] Navigate to `/admin/products`
- [ ] Click "Add New Product"
- [ ] Fill product form
- [ ] Upload image
- [ ] Submit successfully
- [ ] Product appears in list

### View Products
- [ ] Navigate to `/shop`
- [ ] Products display correctly
- [ ] Images load properly
- [ ] Prices show correctly
- [ ] Add to cart button visible

### Edit Product (Admin)
- [ ] Go to admin products
- [ ] Click "Edit" on a product
- [ ] Modify details
- [ ] Save successfully
- [ ] Changes reflected

### Delete Product (Admin)
- [ ] Go to admin products
- [ ] Click "Delete" on a product
- [ ] Confirm deletion
- [ ] Product removed from list

## ✅ Shopping Flow Tests

### Browse Products
- [ ] Login as customer
- [ ] Navigate to `/shop`
- [ ] Products visible
- [ ] Can switch retail/bulk mode
- [ ] Product details clickable

### Add to Cart
- [ ] Click "Add to Cart" on product
- [ ] Success message appears
- [ ] Cart count updates (if implemented)
- [ ] Can add multiple products

### View Cart
- [ ] Navigate to `/cart`
- [ ] Cart items display
- [ ] Quantities correct
- [ ] Subtotals calculated
- [ ] Total amount correct

### Update Cart
- [ ] Change quantity
- [ ] Click update
- [ ] Quantity updated
- [ ] Total recalculated

### Remove from Cart
- [ ] Click remove button
- [ ] Item removed
- [ ] Total updated
- [ ] Success message shown

## ✅ Address Management Tests

### Add Address
- [ ] Navigate to `/addresses`
- [ ] Click "Add New Address"
- [ ] Fill address form
- [ ] Submit successfully
- [ ] Address appears in list

### Set Default Address
- [ ] Add address with "default" checked
- [ ] Address marked as default
- [ ] Previous default unmarked

## ✅ Checkout Tests

### Checkout Flow
- [ ] Cart has items
- [ ] Navigate to `/checkout`
- [ ] Order summary displays
- [ ] Address selection works
- [ ] Payment method selection works
- [ ] Can add remarks

### Place Order
- [ ] Fill checkout form
- [ ] Select address
- [ ] Select payment method (COD)
- [ ] Submit order
- [ ] Order created successfully
- [ ] Redirected to order detail
- [ ] Order number generated

### View Orders
- [ ] Navigate to `/orders`
- [ ] Order appears in list
- [ ] Status shows correctly
- [ ] Amount correct
- [ ] Can click to view details

### Order Details
- [ ] Click on order
- [ ] All items listed
- [ ] Delivery address shown
- [ ] Total breakdown correct
- [ ] Status visible

## ✅ Admin Dashboard Tests

### Dashboard Access
- [ ] Login as admin
- [ ] Navigate to `/admin`
- [ ] Statistics display
- [ ] Total orders count
- [ ] Total products count
- [ ] Revenue amount
- [ ] Pending orders count

### Recent Orders
- [ ] Recent orders list visible
- [ ] Order details correct
- [ ] Can click to view details

### Manage Orders
- [ ] Navigate to `/admin/orders`
- [ ] All orders listed
- [ ] Can update status
- [ ] Status changes save
- [ ] Customer info visible

## ✅ API Tests

### Products API
- [ ] Access `/api/products`
- [ ] JSON response received
- [ ] Products listed
- [ ] Correct format

### Cart Count API
- [ ] Login first
- [ ] Access `/api/cart/count`
- [ ] JSON response received
- [ ] Count correct

## ✅ Error Handling Tests

### 404 Page
- [ ] Visit non-existent URL
- [ ] Custom 404 page shows
- [ ] "Go Home" button works

### Form Validation
- [ ] Try invalid email
- [ ] Error message shows
- [ ] Try short password
- [ ] Error message shows
- [ ] Try duplicate username
- [ ] Error message shows

### Unauthorized Access
- [ ] Logout
- [ ] Try to access `/admin`
- [ ] Redirected to login
- [ ] Flash message shows

## ✅ Security Tests

### CSRF Protection
- [ ] Forms have CSRF tokens
- [ ] Forms submit successfully
- [ ] No CSRF errors

### Password Security
- [ ] Passwords not visible in database
- [ ] Login with wrong password fails
- [ ] Password requirements enforced

### Role-Based Access
- [ ] Customer can't access admin routes
- [ ] Admin can access all routes
- [ ] Proper authorization checks

## ✅ UI/UX Tests

### Responsive Design
- [ ] Resize browser window
- [ ] Layout adapts
- [ ] Mobile view works
- [ ] No horizontal scroll

### Navigation
- [ ] All nav links work
- [ ] Active states correct
- [ ] Logout works
- [ ] Breadcrumbs clear

### Flash Messages
- [ ] Success messages show
- [ ] Error messages show
- [ ] Messages dismissible
- [ ] Proper styling

### Forms
- [ ] Labels clear
- [ ] Placeholders helpful
- [ ] Validation messages clear
- [ ] Submit buttons work

## ✅ Performance Tests

### Page Load
- [ ] Pages load quickly
- [ ] Images load properly
- [ ] No long delays
- [ ] Smooth navigation

### Database
- [ ] Queries execute fast
- [ ] No N+1 query issues
- [ ] Proper indexing

## ✅ Documentation Tests

### README
- [ ] README.md exists
- [ ] Installation steps clear
- [ ] Examples provided
- [ ] Contact info present

### API Documentation
- [ ] API_DOCUMENTATION.md exists
- [ ] Endpoints documented
- [ ] Examples provided
- [ ] Response formats shown

### Quick Start
- [ ] QUICKSTART.md exists
- [ ] Steps easy to follow
- [ ] Screenshots/examples helpful
- [ ] Troubleshooting section

## ✅ Configuration Tests

### Environment Variables
- [ ] .env file created
- [ ] SECRET_KEY set
- [ ] DATABASE_URL correct
- [ ] Optional vars documented

### File Uploads
- [ ] Upload directory exists
- [ ] Permissions correct
- [ ] Files upload successfully
- [ ] File types validated

## ✅ Production Readiness

### Security
- [ ] SECRET_KEY is strong
- [ ] Admin password changed
- [ ] CSRF enabled
- [ ] SQL injection protected

### Configuration
- [ ] Production settings ready
- [ ] Database configured
- [ ] Email configured (optional)
- [ ] Payment configured (optional)

### Deployment
- [ ] Dockerfile present
- [ ] docker-compose.yml present
- [ ] Deployment guide available
- [ ] Environment template provided

## 🎉 Final Verification

### Complete System Test
- [ ] Register new user
- [ ] Login successfully
- [ ] Browse products
- [ ] Add to cart
- [ ] Add address
- [ ] Complete checkout
- [ ] View order
- [ ] Login as admin
- [ ] View dashboard
- [ ] Manage products
- [ ] Manage orders
- [ ] Logout

### All Tests Passed?
- [ ] ✅ YES - Ready to use!
- [ ] ❌ NO - Check troubleshooting section

## 🐛 Troubleshooting

### Common Issues

**Port already in use:**
```python
# In app.py, change:
app.run(debug=True, port=5001)
```

**Database errors:**
```bash
# Delete and recreate:
del sweetmart.db
python setup.py
```

**Import errors:**
```bash
pip install -r requirements.txt --force-reinstall
```

**Permission errors:**
```bash
# Check directory permissions
chmod -R 755 static/uploads
```

## 📞 Need Help?

- Check README.md
- Review QUICKSTART.md
- Read API_DOCUMENTATION.md
- Check DEPLOYMENT.md
- Review error logs

## ✅ Installation Complete!

If all checkboxes are checked, your SweetMart installation is complete and ready to use!

**Next Steps:**
1. Customize branding
2. Add your products
3. Configure email (optional)
4. Set up payments (optional)
5. Deploy to production

**Congratulations! 🎉**

---

Last Updated: February 13, 2026

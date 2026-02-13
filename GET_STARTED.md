# 🚀 Get Started with SweetMart

Welcome! This guide will get you up and running in just a few minutes.

## 🎯 What You're Getting

A complete, production-ready SaaS e-commerce platform with:
- User authentication & authorization
- Shopping cart & checkout
- Order management
- Admin dashboard
- Payment integration ready
- Multi-tenant support
- API endpoints
- And much more!

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Setup
```bash
python setup.py
```

### Step 3: Start Application
```bash
python app.py
```

**That's it!** Visit http://localhost:5000

## 🔑 Default Login

**Admin Account:**
- Email: `admin@sweetmart.com`
- Password: `admin123`

⚠️ **Change this password immediately!**

## 📚 Documentation Guide

### For First-Time Users
1. **Start here**: [QUICKSTART.md](QUICKSTART.md)
2. **Then read**: [README.md](README.md)
3. **Check features**: [FEATURES.md](FEATURES.md)

### For Developers
1. **API Reference**: [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
2. **Code structure**: [README.md](README.md)
3. **Extend features**: Review `app.py` and `models.py`

### For Deployment
1. **Production setup**: [DEPLOYMENT.md](DEPLOYMENT.md)
2. **Docker setup**: See `Dockerfile` and `docker-compose.yml`
3. **Configuration**: Review `config.py` and `.env.example`

### For Testing
1. **Installation check**: [INSTALLATION_CHECKLIST.md](INSTALLATION_CHECKLIST.md)
2. **Feature testing**: Follow checklist items
3. **API testing**: Use examples in API_DOCUMENTATION.md

## 🎓 Learning Path

### Beginner (Day 1)
1. Run setup script
2. Login as admin
3. Add a product
4. Register as customer
5. Make a test purchase

### Intermediate (Week 1)
1. Customize templates
2. Add more products
3. Configure email
4. Test all features
5. Read documentation

### Advanced (Month 1)
1. Deploy to production
2. Set up payment gateways
3. Configure domain & SSL
4. Add custom features
5. Scale infrastructure

## 🛠️ Common Tasks

### Add Your First Product
1. Login as admin
2. Go to `/admin/products`
3. Click "Add New Product"
4. Fill details and upload image
5. Click "Save Product"

### Make a Test Order
1. Register new customer account
2. Browse `/shop`
3. Add items to cart
4. Go to `/cart`
5. Proceed to checkout
6. Add delivery address
7. Place order with COD

### View Analytics
1. Login as admin
2. Go to `/admin`
3. View dashboard statistics
4. Check recent orders
5. Monitor revenue

## 🎨 Customization

### Change Colors
Edit template files in `templates/` directory:
```css
/* Find and replace colors */
--pink: #ff4d8d;  /* Your primary color */
--purple: #6a2cff;  /* Your secondary color */
```

### Add Logo
1. Add logo image to `static/`
2. Edit `templates/base.html`
3. Replace text logo with image

### Modify Email Templates
Edit email content in `app.py`:
```python
def send_order_email(order):
    # Customize email content here
```

## 🔧 Configuration

### Email Setup
Edit `.env`:
```env
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Payment Setup
Edit `.env`:
```env
STRIPE_SECRET_KEY=sk_test_...
RAZORPAY_KEY_ID=rzp_test_...
```

### Database (Production)
Edit `.env`:
```env
DATABASE_URL=postgresql://user:pass@localhost/sweetmart
```

## 📱 Features Overview

### Customer Features
- ✅ User registration & login
- ✅ Browse products (retail/bulk)
- ✅ Shopping cart
- ✅ Multiple addresses
- ✅ Order placement
- ✅ Order tracking
- ✅ Order history

### Admin Features
- ✅ Dashboard with analytics
- ✅ Product management
- ✅ Order management
- ✅ Status updates
- ✅ Revenue tracking
- ✅ Customer management

### Business Features
- ✅ Bulk pricing & discounts
- ✅ Tax calculation
- ✅ Delivery charges
- ✅ Multiple payment methods
- ✅ Email notifications
- ✅ Stock management

## 🚀 Deployment Options

### Option 1: Traditional Server
```bash
# See DEPLOYMENT.md for full guide
sudo apt install nginx postgresql
# Configure and deploy
```

### Option 2: Docker
```bash
docker-compose up -d
```

### Option 3: Cloud Platform
- Heroku: `git push heroku main`
- AWS: Use Elastic Beanstalk
- DigitalOcean: Use App Platform

## 🐛 Troubleshooting

### Application won't start
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check for errors
python app.py
```

### Database issues
```bash
# Delete and recreate
del sweetmart.db  # Windows
rm sweetmart.db   # Linux/Mac

# Run setup again
python setup.py
```

### Port already in use
```python
# Edit app.py, change port:
app.run(debug=True, port=5001)
```

## 📞 Getting Help

### Documentation
- [README.md](README.md) - Complete documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick setup guide
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference
- [DEPLOYMENT.md](DEPLOYMENT.md) - Production deployment
- [FEATURES.md](FEATURES.md) - Feature list

### Support
- Check documentation first
- Review error messages
- Check logs
- Verify configuration

## ✅ Next Steps

After getting started:

1. **Immediate**
   - [ ] Change admin password
   - [ ] Add test products
   - [ ] Test complete flow
   - [ ] Review documentation

2. **This Week**
   - [ ] Customize branding
   - [ ] Add real products
   - [ ] Configure email
   - [ ] Test on mobile

3. **This Month**
   - [ ] Deploy to production
   - [ ] Set up payments
   - [ ] Configure domain
   - [ ] Start marketing

## 🎉 Success Checklist

- [ ] Application running
- [ ] Can login as admin
- [ ] Can add products
- [ ] Can register customer
- [ ] Can place order
- [ ] Dashboard shows data
- [ ] All features working

## 💡 Pro Tips

1. **Start Simple**: Use default settings first
2. **Test Thoroughly**: Try all features before customizing
3. **Read Docs**: Documentation has answers to most questions
4. **Backup Data**: Regular backups are essential
5. **Monitor Logs**: Check for errors regularly
6. **Update Regularly**: Keep dependencies updated
7. **Secure First**: Change default passwords immediately
8. **Test Payments**: Use test mode for payment gateways
9. **Optimize Images**: Compress product images
10. **Plan Scaling**: Think about growth from day one

## 🏆 You're Ready!

You now have everything you need to:
- Run a complete e-commerce platform
- Manage products and orders
- Process customer purchases
- Track revenue and analytics
- Scale your business

**Start building your sweet shop empire today!** 🍫

---

**Questions?** Check the documentation or review the code.

**Ready to deploy?** See [DEPLOYMENT.md](DEPLOYMENT.md)

**Need features?** See [FEATURES.md](FEATURES.md) for what's included.

---

Built with ❤️ for SweetMart | Last Updated: February 13, 2026

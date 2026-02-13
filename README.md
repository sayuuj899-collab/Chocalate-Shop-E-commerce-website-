# SweetMart - Enterprise SaaS E-Commerce Platform

A production-ready, multi-tenant e-commerce platform for sweet shops with retail and bulk ordering capabilities.

## Features

### Core Features
- **Multi-tenancy**: Support for multiple vendors/stores
- **User Authentication**: Secure registration, login, and role-based access control
- **Product Management**: Full CRUD operations with image uploads
- **Shopping Cart**: Session-based cart with real-time updates
- **Order Management**: Complete order lifecycle tracking
- **Payment Integration**: Ready for Stripe, Razorpay, and COD
- **Address Management**: Multiple delivery addresses per user
- **Email Notifications**: Order confirmations and updates
- **Admin Dashboard**: Analytics, reporting, and management tools
- **RESTful API**: Mobile app ready endpoints

### Business Features
- Retail and bulk ordering modes
- Automatic bulk discounts
- Stock management
- Featured products
- Order status tracking
- Payment status tracking
- Tax and delivery charge calculation

### Security Features
- Password hashing with Werkzeug
- CSRF protection with Flask-WTF
- Input validation
- SQL injection prevention
- Secure file uploads
- Role-based access control

## Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd sweetmart
```

2. Create and activate virtual environment:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
copy .env.example .env
# Edit .env with your configuration
```

5. Initialize database:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Default Credentials

- **Admin Account**:
  - Email: admin@sweetmart.com
  - Password: admin123
  - **⚠️ Change this immediately in production!**

## Configuration

Edit `.env` file for:
- Database URL
- Secret key
- Email server settings
- Payment gateway credentials
- Redis URL (for sessions)

## Project Structure

```
sweetmart/
├── app.py                 # Main application file
├── models.py              # Database models
├── forms.py               # WTForms definitions
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── static/
│   └── uploads/          # Product images
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── shop.html
│   ├── cart.html
│   ├── checkout.html
│   ├── orders.html
│   ├── admin_*.html
│   └── ...
└── migrations/           # Database migrations
```

## API Endpoints

### Public Endpoints
- `GET /api/products` - List all active products
- `GET /api/cart/count` - Get cart item count (authenticated)

### Authentication
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Shopping
- `GET /shop` - Browse products
- `GET /product/<id>` - Product details
- `POST /cart/add/<id>` - Add to cart
- `GET /cart` - View cart
- `POST /checkout` - Place order

### Admin (Requires Authentication)
- `GET /admin` - Dashboard
- `GET /admin/products` - Manage products
- `POST /admin/product/add` - Add product
- `POST /admin/product/edit/<id>` - Edit product
- `POST /admin/product/delete/<id>` - Delete product
- `GET /admin/orders` - Manage orders
- `POST /admin/order/<id>/update-status` - Update order status

## Database Schema

### Users
- Authentication and profile information
- Role-based access (customer, vendor, admin)
- Multi-tenant support

### Vendors
- Store information
- Multi-store support
- Commission tracking

### Products
- Product details
- Pricing and discounts
- Stock management
- Vendor association

### Orders
- Order tracking
- Payment information
- Delivery details
- Status management

### Cart & Addresses
- Shopping cart items
- Multiple delivery addresses

## Deployment

### Production Checklist
1. Change SECRET_KEY in .env
2. Change default admin password
3. Set FLASK_ENV=production
4. Use PostgreSQL instead of SQLite
5. Configure email server
6. Set up payment gateways
7. Enable HTTPS
8. Configure Redis for sessions
9. Set up logging and monitoring
10. Configure backup strategy

### Using Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Using Docker (Optional)
Create a Dockerfile and docker-compose.yml for containerized deployment.

## Payment Integration

### Stripe
1. Get API keys from Stripe Dashboard
2. Add to .env file
3. Implement webhook handlers

### Razorpay
1. Get API keys from Razorpay Dashboard
2. Add to .env file
3. Configure payment flow

## Email Configuration

Configure SMTP settings in .env:
- Gmail: Use app-specific password
- SendGrid: Use API key
- AWS SES: Configure credentials

## Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- Create an issue on GitHub
- Email: support@sweetmart.com

## Roadmap

- [ ] Mobile app (React Native)
- [ ] Advanced analytics
- [ ] Inventory management
- [ ] Vendor dashboard
- [ ] Customer reviews
- [ ] Wishlist functionality
- [ ] Coupon system
- [ ] Referral program
- [ ] Multi-language support
- [ ] Advanced search and filters

---

Built with ❤️ using Flask

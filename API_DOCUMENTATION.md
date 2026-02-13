# SweetMart API Documentation

## Base URL
```
Development: http://localhost:5000
Production: https://your-domain.com
```

## Authentication

Most endpoints require authentication using Flask-Login session cookies.

### Register User
```http
POST /register
Content-Type: application/x-www-form-urlencoded

username=johndoe&email=john@example.com&full_name=John Doe&password=secret123&confirm_password=secret123
```

**Response:**
```
Redirect to /login with success message
```

### Login
```http
POST /login
Content-Type: application/x-www-form-urlencoded

email=john@example.com&password=secret123&remember_me=true
```

**Response:**
```
Redirect to / with session cookie
```

### Logout
```http
GET /logout
```

**Response:**
```
Redirect to / with session cleared
```

## Products

### List Products (API)
```http
GET /api/products
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Premium Chocolate Box",
    "price": 499.99,
    "mode": "RETAIL_AND_BULK",
    "image_url": "static/uploads/chocolate.jpg"
  }
]
```

### Browse Products (Web)
```http
GET /shop?mode=retail&vendor=store-slug
```

**Query Parameters:**
- `mode`: retail | bulk (default: retail)
- `vendor`: vendor slug (optional)

### Product Detail
```http
GET /product/<product_id>
```

**Response:**
```html
Product detail page with full information
```

## Shopping Cart

### View Cart
```http
GET /cart
```

**Authentication:** Required

**Response:**
```html
Cart page with items and total
```

### Get Cart Count (API)
```http
GET /api/cart/count
```

**Authentication:** Required

**Response:**
```json
{
  "count": 3
}
```

### Add to Cart
```http
POST /cart/add/<product_id>
Content-Type: application/x-www-form-urlencoded

quantity=2
```

**Authentication:** Required

**Response:**
```
Redirect to /shop with success message
```

### Update Cart Item
```http
POST /cart/update/<item_id>
Content-Type: application/x-www-form-urlencoded

quantity=5
```

**Authentication:** Required

**Response:**
```
Redirect to /cart with success message
```

### Remove from Cart
```http
POST /cart/remove/<item_id>
```

**Authentication:** Required

**Response:**
```
Redirect to /cart with success message
```

## Orders

### Checkout
```http
GET /checkout
```

**Authentication:** Required

**Response:**
```html
Checkout page with order summary
```

### Place Order
```http
POST /checkout
Content-Type: application/x-www-form-urlencoded

address_id=1&payment_method=cod&remarks=Please deliver in evening
```

**Authentication:** Required

**Response:**
```
Redirect to /order/<order_id> with success message
```

### View Orders
```http
GET /orders
```

**Authentication:** Required

**Response:**
```html
List of user's orders
```

### Order Detail
```http
GET /order/<order_id>
```

**Authentication:** Required

**Response:**
```html
Detailed order information
```

## Addresses

### List Addresses
```http
GET /addresses
```

**Authentication:** Required

**Response:**
```html
List of user's saved addresses
```

### Add Address
```http
POST /address/add
Content-Type: application/x-www-form-urlencoded

full_name=John Doe&phone=1234567890&address_line1=123 Main St&city=Mumbai&state=Maharashtra&pincode=400001&is_default=true
```

**Authentication:** Required

**Response:**
```
Redirect to /addresses with success message
```

## Admin Endpoints

All admin endpoints require authentication with admin or vendor role.

### Admin Dashboard
```http
GET /admin
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```html
Dashboard with statistics and recent orders
```

### Manage Products
```http
GET /admin/products
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```html
List of all products with edit/delete options
```

### Add Product
```http
POST /admin/product/add
Content-Type: multipart/form-data

name=New Product&description=Description&retail_price=299.99&mode=RETAIL_ONLY&stock_quantity=100&image=<file>
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```
Redirect to /admin/products with success message
```

### Edit Product
```http
POST /admin/product/edit/<product_id>
Content-Type: multipart/form-data

name=Updated Product&retail_price=349.99&stock_quantity=150
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```
Redirect to /admin/products with success message
```

### Delete Product
```http
POST /admin/product/delete/<product_id>
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```
Redirect to /admin/products with success message
```

### Manage Orders
```http
GET /admin/orders
```

**Authentication:** Required (Admin/Vendor)

**Response:**
```html
List of all orders with status management
```

### Update Order Status
```http
POST /admin/order/<order_id>/update-status
Content-Type: application/x-www-form-urlencoded

status=shipped
```

**Authentication:** Required (Admin/Vendor)

**Valid Status Values:**
- pending
- confirmed
- processing
- shipped
- delivered
- cancelled

**Response:**
```
Redirect to /admin/orders with success message
```

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid request parameters"
}
```

### 401 Unauthorized
```
Redirect to /login
```

### 403 Forbidden
```html
Access denied message
```

### 404 Not Found
```html
404 error page
```

### 500 Internal Server Error
```html
500 error page
```

## Rate Limiting

Currently no rate limiting implemented. Recommended for production:
- 100 requests per minute per IP for API endpoints
- 1000 requests per hour for authenticated users

## Webhooks (Future)

### Payment Webhook
```http
POST /webhook/payment
Content-Type: application/json

{
  "event": "payment.success",
  "order_id": "ORD20260213ABC123",
  "payment_id": "pay_xyz123",
  "amount": 1299.99
}
```

## Data Models

### User
```json
{
  "id": 1,
  "username": "johndoe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "phone": "1234567890",
  "role": "customer",
  "is_active": true,
  "created_at": "2026-02-13T10:30:00Z"
}
```

### Product
```json
{
  "id": 1,
  "name": "Premium Chocolate Box",
  "description": "Delicious assorted chocolates",
  "sku": "SKU123ABC",
  "retail_price": 499.99,
  "mode": "RETAIL_AND_BULK",
  "bulk_min_qty": 10,
  "bulk_discount_percent": 15,
  "stock_quantity": 100,
  "image_url": "static/uploads/chocolate.jpg",
  "is_active": true,
  "featured": false,
  "created_at": "2026-02-13T10:30:00Z"
}
```

### Order
```json
{
  "id": 1,
  "order_number": "ORD20260213ABC123",
  "user_id": 1,
  "delivery_name": "John Doe",
  "delivery_phone": "1234567890",
  "delivery_address": "123 Main St, Apt 4B",
  "delivery_city": "Mumbai",
  "delivery_pincode": "400001",
  "subtotal": 1199.99,
  "tax_amount": 60.00,
  "delivery_charge": 50.00,
  "total_amount": 1309.99,
  "status": "confirmed",
  "payment_status": "paid",
  "payment_method": "cod",
  "created_at": "2026-02-13T10:30:00Z"
}
```

## Best Practices

1. **Always use HTTPS in production**
2. **Validate all input data**
3. **Handle errors gracefully**
4. **Use proper HTTP status codes**
5. **Implement rate limiting**
6. **Log all API requests**
7. **Version your API** (e.g., /api/v1/)
8. **Document all endpoints**
9. **Use authentication tokens for mobile apps**
10. **Implement CORS for cross-origin requests**

## Mobile App Integration

For mobile apps, consider implementing:
- JWT token authentication
- RESTful JSON responses for all endpoints
- Pagination for list endpoints
- Image optimization
- Push notifications
- Offline support

## Support

For API questions:
- Email: api@sweetmart.com
- Documentation: https://docs.sweetmart.com
- Status: https://status.sweetmart.com

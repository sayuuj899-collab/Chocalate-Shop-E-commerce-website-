from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, FloatField, IntegerField, SelectField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError
from flask_wtf.file import FileField, FileAllowed
from models import User

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    full_name = StringField('Full Name', validators=[DataRequired(), Length(max=100)])
    phone = StringField('Phone', validators=[Optional(), Length(max=20)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already taken.')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered.')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')

class ProductForm(FlaskForm):
    name = StringField('Product Name', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Description', validators=[Optional()])
    sku = StringField('SKU', validators=[Optional(), Length(max=50)])
    retail_price = FloatField('Retail Price', validators=[DataRequired()])
    mode = SelectField('Selling Mode', choices=[
        ('RETAIL_ONLY', 'Retail Only'),
        ('BULK_ONLY', 'Bulk Only'),
        ('RETAIL_AND_BULK', 'Retail + Bulk')
    ], validators=[DataRequired()])
    bulk_min_qty = IntegerField('Bulk Minimum Quantity', validators=[Optional()])
    bulk_discount_percent = IntegerField('Bulk Discount %', validators=[Optional()])
    stock_quantity = IntegerField('Stock Quantity', validators=[Optional()])
    image = FileField('Product Image', validators=[FileAllowed(['jpg', 'png', 'jpeg', 'webp', 'avif'])])
    featured = BooleanField('Featured Product')

class AddressForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(max=100)])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=20)])
    address_line1 = StringField('Address Line 1', validators=[DataRequired(), Length(max=200)])
    address_line2 = StringField('Address Line 2', validators=[Optional(), Length(max=200)])
    city = StringField('City', validators=[DataRequired(), Length(max=100)])
    state = StringField('State', validators=[DataRequired(), Length(max=100)])
    pincode = StringField('Pincode', validators=[DataRequired(), Length(max=10)])
    is_default = BooleanField('Set as Default Address')

class CheckoutForm(FlaskForm):
    address_id = SelectField('Delivery Address', coerce=int, validators=[DataRequired()])
    payment_method = SelectField('Payment Method', choices=[
        ('cod', 'Cash on Delivery'),
        ('stripe', 'Credit/Debit Card (Stripe)'),
        ('razorpay', 'Razorpay')
    ], validators=[DataRequired()])
    remarks = TextAreaField('Order Remarks', validators=[Optional()])

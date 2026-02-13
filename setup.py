"""
SweetMart Setup Script
Run this to quickly set up the application
"""
import os
import secrets
import subprocess
import sys

def generate_secret_key():
    """Generate a secure secret key"""
    return secrets.token_hex(32)

def create_env_file():
    """Create .env file from template"""
    if os.path.exists('.env'):
        response = input('.env file already exists. Overwrite? (y/N): ')
        if response.lower() != 'y':
            print('Skipping .env creation')
            return
    
    secret_key = generate_secret_key()
    
    env_content = f"""FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY={secret_key}
DATABASE_URL=sqlite:///sweetmart.db

# Email Configuration (Optional - configure for production)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Payment Gateways (Optional - configure for production)
STRIPE_PUBLIC_KEY=pk_test_your_key
STRIPE_SECRET_KEY=sk_test_your_key
RAZORPAY_KEY_ID=your_razorpay_key
RAZORPAY_KEY_SECRET=your_razorpay_secret

# Redis (Optional - for production)
REDIS_URL=redis://localhost:6379/0

# Admin
ADMIN_EMAIL=admin@sweetmart.com
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print('✓ Created .env file with secure secret key')

def install_dependencies():
    """Install Python dependencies"""
    print('Installing dependencies...')
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print('✓ Dependencies installed')
    except subprocess.CalledProcessError:
        print('✗ Failed to install dependencies')
        sys.exit(1)

def create_directories():
    """Create necessary directories"""
    os.makedirs('static/uploads', exist_ok=True)
    print('✓ Created directories')

def initialize_database():
    """Initialize the database"""
    print('Initializing database...')
    try:
        # Import here to ensure dependencies are installed
        from app import app, db
        with app.app_context():
            db.create_all()
        print('✓ Database initialized')
    except Exception as e:
        print(f'✗ Failed to initialize database: {e}')
        sys.exit(1)

def main():
    """Main setup function"""
    print('=' * 50)
    print('SweetMart Setup')
    print('=' * 50)
    print()
    
    # Check Python version
    if sys.version_info < (3, 8):
        print('✗ Python 3.8 or higher is required')
        sys.exit(1)
    
    print('✓ Python version OK')
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    install_dependencies()
    
    # Create directories
    create_directories()
    
    # Initialize database
    initialize_database()
    
    print()
    print('=' * 50)
    print('Setup Complete!')
    print('=' * 50)
    print()
    print('Default admin credentials:')
    print('  Email: admin@sweetmart.com')
    print('  Password: admin123')
    print()
    print('⚠️  IMPORTANT: Change the admin password immediately!')
    print()
    print('To start the application:')
    print('  python app.py')
    print()
    print('Then visit: http://localhost:5000')
    print()

if __name__ == '__main__':
    main()

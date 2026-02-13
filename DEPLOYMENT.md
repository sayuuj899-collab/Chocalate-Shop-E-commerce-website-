# SweetMart Deployment Guide

## Quick Start (Development)

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Run application
python app.py
```

Visit `http://localhost:5000`

## Production Deployment

### Option 1: Traditional Server (Ubuntu/Debian)

#### 1. Server Setup
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3.11 python3-pip python3-venv nginx postgresql redis-server -y

# Create application user
sudo useradd -m -s /bin/bash sweetmart
sudo su - sweetmart
```

#### 2. Application Setup
```bash
# Clone repository
git clone <your-repo-url> /home/sweetmart/app
cd /home/sweetmart/app

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Database Setup
```bash
# Create PostgreSQL database
sudo -u postgres psql
CREATE DATABASE sweetmart;
CREATE USER sweetmart WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE sweetmart TO sweetmart;
\q

# Update .env with database URL
DATABASE_URL=postgresql://sweetmart:your_secure_password@localhost/sweetmart
```

#### 4. Configure Environment
```bash
# Edit .env file
nano .env

# Set production values:
FLASK_ENV=production
SECRET_KEY=<generate-strong-random-key>
DATABASE_URL=postgresql://sweetmart:password@localhost/sweetmart
```

#### 5. Initialize Database
```bash
flask db upgrade
```

#### 6. Configure Gunicorn
```bash
# Create systemd service
sudo nano /etc/systemd/system/sweetmart.service
```

Add:
```ini
[Unit]
Description=SweetMart Gunicorn Application
After=network.target

[Service]
User=sweetmart
Group=sweetmart
WorkingDirectory=/home/sweetmart/app
Environment="PATH=/home/sweetmart/app/venv/bin"
ExecStart=/home/sweetmart/app/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable sweetmart
sudo systemctl start sweetmart
sudo systemctl status sweetmart
```

#### 7. Configure Nginx
```bash
sudo nano /etc/nginx/sites-available/sweetmart
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /home/sweetmart/app/static;
        expires 30d;
    }

    client_max_body_size 16M;
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/sweetmart /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 8. SSL with Let's Encrypt
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### Option 2: Docker Deployment

#### 1. Install Docker
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

#### 2. Configure Environment
```bash
# Create .env file
cp .env.example .env
# Edit with production values
```

#### 3. Build and Run
```bash
# Build and start containers
docker-compose up -d

# Check logs
docker-compose logs -f

# Run migrations
docker-compose exec web flask db upgrade
```

#### 4. Nginx Reverse Proxy
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Option 3: Cloud Platforms

#### Heroku
```bash
# Install Heroku CLI
# Login
heroku login

# Create app
heroku create sweetmart-app

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Add Redis
heroku addons:create heroku-redis:hobby-dev

# Set environment variables
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=your-secret-key

# Deploy
git push heroku main

# Run migrations
heroku run flask db upgrade
```

#### AWS Elastic Beanstalk
```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 sweetmart

# Create environment
eb create sweetmart-env

# Deploy
eb deploy
```

#### DigitalOcean App Platform
1. Connect GitHub repository
2. Configure build settings
3. Add PostgreSQL database
4. Add Redis
5. Set environment variables
6. Deploy

## Post-Deployment Checklist

### Security
- [ ] Change default admin password
- [ ] Generate strong SECRET_KEY
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall (UFW)
- [ ] Set up fail2ban
- [ ] Regular security updates
- [ ] Backup encryption keys

### Performance
- [ ] Enable Redis caching
- [ ] Configure CDN for static files
- [ ] Set up database connection pooling
- [ ] Enable gzip compression
- [ ] Optimize images

### Monitoring
- [ ] Set up error tracking (Sentry)
- [ ] Configure logging
- [ ] Set up uptime monitoring
- [ ] Database performance monitoring
- [ ] Set up alerts

### Backup
- [ ] Database backup schedule
- [ ] File upload backups
- [ ] Configuration backups
- [ ] Test restore procedures

### Email
- [ ] Configure SMTP server
- [ ] Test email delivery
- [ ] Set up email templates
- [ ] Configure SPF/DKIM

### Payment
- [ ] Configure payment gateways
- [ ] Test payment flow
- [ ] Set up webhooks
- [ ] Configure refund process

## Maintenance

### Update Application
```bash
# Pull latest code
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
flask db upgrade

# Restart service
sudo systemctl restart sweetmart
```

### Database Backup
```bash
# Backup
pg_dump sweetmart > backup_$(date +%Y%m%d).sql

# Restore
psql sweetmart < backup_20260213.sql
```

### View Logs
```bash
# Application logs
sudo journalctl -u sweetmart -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

## Scaling

### Horizontal Scaling
- Use load balancer (Nginx, HAProxy)
- Multiple application servers
- Shared Redis for sessions
- Centralized PostgreSQL

### Vertical Scaling
- Increase server resources
- Optimize database queries
- Enable caching
- Use CDN

## Troubleshooting

### Application won't start
```bash
# Check logs
sudo journalctl -u sweetmart -n 50

# Check permissions
ls -la /home/sweetmart/app

# Test manually
source venv/bin/activate
gunicorn -w 1 -b 127.0.0.1:8000 app:app
```

### Database connection issues
```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Test connection
psql -U sweetmart -d sweetmart -h localhost
```

### 502 Bad Gateway
```bash
# Check if application is running
sudo systemctl status sweetmart

# Check Nginx configuration
sudo nginx -t

# Check firewall
sudo ufw status
```

## Support

For deployment issues:
- Check logs first
- Review configuration
- Consult documentation
- Contact support team

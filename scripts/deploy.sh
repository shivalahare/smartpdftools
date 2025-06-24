#!/bin/bash
set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting deployment process..."

# 0. Fix permissions for media directory BEFORE pulling code
echo "Fixing permissions for media directory BEFORE pulling code..."
if [ -d "media" ]; then
    echo "Setting proper permissions on media directory..."
    sudo -n chown -R $(whoami):$(whoami) media
    sudo -n find media -type d -exec chmod 755 {} \;
    sudo -n find media -type f -exec chmod 644 {} \;
fi

# 1. Pull the latest code
echo "Pulling latest code..."
git fetch origin main
git reset --hard origin/main  # This ensures we're exactly at the latest commit
echo "Current commit: $(git rev-parse HEAD)"
echo "Current branch: $(git branch --show-current)"

# 2. Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate || source .venv/bin/activate

# 3. Install/update dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

# 4. Run migrations
echo "Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# 5. Fix permissions for static files directory BEFORE collecting
echo "Fixing permissions for static files BEFORE collecting..."
STATIC_DIR="staticfiles"
if [ -d "$STATIC_DIR" ]; then
    echo "Setting proper permissions on $STATIC_DIR directory..."
    sudo -n chown -R $(whoami):$(whoami) $STATIC_DIR
    sudo -n find $STATIC_DIR -type d -exec chmod 755 {} \;
    sudo -n find $STATIC_DIR -type f -exec chmod 644 {} \;
else
    echo "Creating $STATIC_DIR directory..."
    mkdir -p $STATIC_DIR
    sudo -n chown -R $(whoami):$(whoami) $STATIC_DIR
    sudo -n chmod 755 $STATIC_DIR
fi

# 6. Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput --clear

# 7. Deactivate virtual environment
echo "Deactivating virtual environment..."
deactivate

# 8. Fix permissions for media and static files
echo "Setting proper permissions for media and static files..."
if [ -d "media" ]; then
    
    # Set ownership to www-data (web server user)
    sudo -n chown -R www-data:www-data media
    
    # Set directory permissions to 775 to allow group write access
    sudo -n find media -type d -exec chmod 775 {} \;
    
    # Set file permissions to 664 to allow group write access
    sudo -n find media -type f -exec chmod 664 {} \;
fi

if [ -d "$STATIC_DIR" ]; then
    sudo -n chown -R www-data:www-data $STATIC_DIR
    sudo -n find $STATIC_DIR -type d -exec chmod 755 {} \;
    sudo -n find $STATIC_DIR -type f -exec chmod 644 {} \;
fi

# 9. Add the application user to the www-data group
echo "Adding application user to www-data group..."
sudo -n usermod -a -G www-data $(whoami)


# 0.1. Ensure system dependencies are installed
echo "Checking for required system packages: libreoffice, poppler-utils..."

install_if_missing() {
    PKG="$1"
    if ! dpkg -s "$PKG" >/dev/null 2>&1; then
        echo "Installing $PKG..."
        sudo -n apt-get update
        sudo -n apt-get install -y "$PKG"
    else
        echo "$PKG is already installed."
    fi
}

install_if_missing libreoffice
install_if_missing poppler-utils
install_if_missing ghostscript
install_if_missing tesseract-ocr

# 10. Restart services
echo "Restarting Application Services..."
sudo -n /bin/systemctl restart gunicorn.service
sudo -n /bin/systemctl reload nginx.service

echo "Services restarted successfully"
echo "🎉 Deployment completed successfully!"



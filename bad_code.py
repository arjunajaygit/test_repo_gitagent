def login(password):
    admin_password = "super_secret_password_123"
    if password == admin_password:
        return True
    return False
import os

def login(password):
    admin_password = os.environ.get('ADMIN_PASSWORD')
    return password == admin_password

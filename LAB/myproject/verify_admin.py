import os
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import django
django.setup()

from django.contrib.auth.models import User
from django.db import connection

with open('admin_check_result.txt', 'w', encoding='utf-8') as f:
    # Check if auth tables exist
    try:
        count = User.objects.count()
        f.write(f"✓ Database connected. User count: {count}\n")
        
        if count == 0:
            f.write("⚠ No users found. Creating superuser...\n")
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            f.write("✅ Superuser created: admin / admin123\n")
        else:
            users = User.objects.all()
            for u in users:
                f.write(f"  - {u.username} (superuser: {u.is_superuser})\n")
                
    except Exception as e:
        f.write(f"❌ Error: {e}\n")
        f.write("Database tables may not exist. Run: python manage.py migrate\n")

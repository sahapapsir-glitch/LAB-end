import os
import sys
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

import django
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    # Check if genre column exists
    cursor.execute("PRAGMA table_info(myapp_movie)")
    columns = [col[1] for col in cursor.fetchall()]
    print(f"Current columns: {columns}")
    
    if 'genre' not in columns:
        print("Adding genre column...")
        try:
            cursor.execute("ALTER TABLE myapp_movie ADD COLUMN genre VARCHAR(100) DEFAULT 'action'")
            print("✓ Column added successfully!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("✓ genre column already exists")

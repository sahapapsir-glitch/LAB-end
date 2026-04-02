import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

import django
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    # Check current schema
    cursor.execute("PRAGMA table_info(myapp_movie)")
    columns = cursor.fetchall()
    column_names = [c[1] for c in columns]
    
    with open('check_result.txt', 'w', encoding='utf-8') as f:
        f.write(f"Columns in myapp_movie: {column_names}\n")
        
        if 'genre' not in column_names:
            f.write("genre column missing - adding it...\n")
            try:
                cursor.execute("ALTER TABLE myapp_movie ADD COLUMN genre VARCHAR(100) DEFAULT 'action'")
                f.write("SUCCESS: genre column added!\n")
            except Exception as e:
                f.write(f"ERROR: {e}\n")
        else:
            f.write("genre column already exists\n")

"""
Fix database tables - create session and auth tables manually if needed
"""
import os
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setup Django
import django
django.setup()

from django.db import connection
from django.core.management import call_command

print("=" * 60)
print("Fixing Database Tables")
print("=" * 60)

# Check what tables exist
with connection.cursor() as cursor:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"\nExisting tables: {tables}")

# Create django_session table if missing
if 'django_session' not in tables:
    print("\nCreating django_session table...")
    with connection.cursor() as cursor:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS django_session (
                session_key VARCHAR(40) PRIMARY KEY NOT NULL,
                session_data TEXT NOT NULL,
                expire_date DATETIME NOT NULL
            )
        ''')
    print("✓ django_session table created")

# Create auth tables if missing
auth_tables = ['auth_user', 'django_admin_log', 'django_content_type']
missing_auth = [t for t in auth_tables if t not in tables]

if missing_auth:
    print(f"\nMissing auth tables: {missing_auth}")
    print("Running migrations...")
    try:
        call_command('migrate', '--run-syncdb', verbosity=0)
        print("✓ Migrations completed")
    except Exception as e:
        print(f"Migration error: {e}")

# Verify tables again
with connection.cursor() as cursor:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"\nFinal tables: {tables}")

# Check for session table specifically
if 'django_session' in tables:
    print("\n✅ django_session table exists - ready for login!")
else:
    print("\n❌ Still missing django_session table")

print("\n" + "=" * 60)
print("Done! Restart your server and try logging in again.")
print("=" * 60)

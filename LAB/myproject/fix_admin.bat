@echo off
chcp 65001 >nul
echo ============================================
echo   ตรวจสอบและซ่อมแซมระบบ Admin
echo ============================================
echo.

if not exist "manage.py" (
    echo [ERROR] ไม่พบไฟล์ manage.py
    pause
    exit /b 1
)

echo [1/4] Running migrations...
python manage.py migrate --run-syncdb
echo.

echo [2/4] Checking admin user...
python -c "
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
count = User.objects.count()
print(f'   Found {count} user(s)')
if count == 0:
    print('   No users found, creating default admin...')
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('   Created: admin / admin123')
else:
    for u in User.objects.all():
        print(f'   - {u.username} (staff:{u.is_staff}, active:{u.is_active})')
        if not u.is_staff:
            u.is_staff = True
            u.save()
            print(f'     Updated {u.username} to staff')
"
echo.

echo [3/4] Checking database tables...
python -c "
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()
from myapp.models import Movie
print(f'   Movies in database: {Movie.objects.count()}')
"
echo.

echo ============================================
echo   เสร็จสิ้น!
echo ============================================
echo.
echo URL สำหรับเข้าใช้งาน:
echo   - Custom Admin: http://localhost:8000/admin-portal/login/
echo   - Django Admin: http://localhost:8000/admin/
echo.
echo หากยังไม่มี superuser:
echo   Username: admin
echo   Password: admin123
echo.
pause

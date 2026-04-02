@echo off
chcp 65001 >nul
echo ==========================================
echo  สร้าง Superuser สำหรับ Admin Dashboard
echo ==========================================
echo.

if not exist "manage.py" (
    echo Error: ไม่พบไฟล์ manage.py
    echo กรุณารันไฟล์นี้ในโฟลเดอร์โปรเจกต์
    pause
    exit /b 1
)

echo กำลังสร้าง superuser...
python manage.py createsuperuser

echo.
echo ==========================================
echo  เสร็จสิ้น!
echo ==========================================
echo.
echo คุณสามารถเข้าสู่ระบบได้ที่:
echo   - Custom Admin: http://localhost:8000/admin-portal/login/
echo   - Django Admin: http://localhost:8000/admin/
echo.
pause

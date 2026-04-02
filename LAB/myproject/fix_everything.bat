@echo off
echo [1/3] กำลังสร้างฐานข้อมูลและตารางที่จำเป็น...
python manage.py migrate --run-syncdb
echo [2/3] กำลังตรวจสอบและสร้าง Admin User (admin/admin123)...
python check_and_create_admin.py
echo [3/3] สำเร็จ! ลองรัน python manage.py runserver อีกครั้ง
pause
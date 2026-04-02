"""
สคริปต์ตรวจสอบและสร้าง superuser อัตโนมัติ
Usage: python check_and_create_admin.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User

print("=" * 50)
print("ตรวจสอบระบบ Admin")
print("=" * 50)

users = User.objects.all()
print(f"\nจำนวนผู้ใช้ทั้งหมด: {users.count()}")

if users.count() == 0:
    print("\n⚠️ ไม่พบผู้ใช้ในระบบ!")
    print("กำลังสร้าง superuser เริ่มต้น...")
    print("-" * 50)
    
    # Create superuser with default credentials
    User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='admin123'
    )
    print("✅ สร้าง superuser สำเร็จ!")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n⚠️ กรุณาเปลี่ยนรหัสผ่านหลังจากเข้าสู่ระบบ")
else:
    print("\nรายชื่อผู้ใช้:")
    for user in users:
        status = []
        if user.is_superuser:
            status.append("superuser")
        if user.is_staff:
            status.append("staff")
        if user.is_active:
            status.append("active")
        print(f"  - {user.username} ({', '.join(status)})")
    
    # Check for any staff users
    staff_users = User.objects.filter(is_staff=True)
    if staff_users.count() == 0:
        print("\n⚠️ ไม่พบผู้ใช้ที่มีสิทธิ์ staff!")
        print("กำลังอัพเดทผู้ใช้แรกให้เป็น staff...")
        first_user = users.first()
        first_user.is_staff = True
        first_user.is_superuser = True
        first_user.save()
        print(f"✅ อัพเดท {first_user.username} เป็น admin สำเร็จ!")

print("\n" + "=" * 50)
print("URL สำหรับเข้าใช้งาน:")
print("  - Custom Admin: http://localhost:8000/admin-portal/login/")
print("  - Django Admin: http://localhost:8000/admin/")
print("=" * 50)

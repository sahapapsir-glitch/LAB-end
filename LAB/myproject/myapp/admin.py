from django.contrib import admin
from .models import Movie, Genre

# 1. ลงทะเบียน Genre ให้ไปโผล่ใน Admin จะได้เพิ่ม/ลดประเภทหนังได้เอง
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    # เปลี่ยนจากการเรียก genre ธรรมดา เป็น method display_genres
    list_display = ['title', 'year', 'rating', 'display_genres', 'created_at']
    list_filter = ['year', 'genres']
    search_fields = ['title', 'description']
    ordering = ['-year']
    
    # 2. เพิ่ม filter_horizontal เพื่อให้กล่องเลือกประเภทในหน้า Add/Edit ใช้งานง่ายขึ้น
    filter_horizontal = ('genres',)

    # 3. สร้างฟังก์ชันเพื่อดึงชื่อประเภททั้งหมดมาต่อกันด้วยลูกน้ำ เพื่อโชว์ในหน้ารวม
    def display_genres(self, obj):
        return ", ".join([genre.name for genre in obj.genres.all()])
    display_genres.short_description = 'ประเภท'
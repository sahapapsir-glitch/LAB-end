from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import connection
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Movie

def create_table_if_not_exists():
    """ตรวจสอบและสร้างตาราง myapp_movie หากยังไม่มีในระบบ"""
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS myapp_movie (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(200) NOT NULL,
                year INTEGER NOT NULL,
                description TEXT,
                image_url VARCHAR(200),
                rating DECIMAL(3,1) DEFAULT 0.0,
                genre VARCHAR(100) DEFAULT 'action',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

# --- หน้าแสดงผลสำหรับผู้ใช้ทั่วไป ---

def home(request):
    """หน้าแรก: แสดงหนังล่าสุด 8 เรื่อง"""
    try:
        create_table_if_not_exists() 
        featured_movies = Movie.objects.all().order_by('-created_at')[:8]
    except Exception:
        featured_movies = []
    return render(request, 'index.html', {'featured_movies': featured_movies})

def movies(request):
    """หน้าแสดงรายการหนังทั้งหมดพร้อมระบบค้นหาและกรอง"""
    try:
        create_table_if_not_exists()
        query_title = request.GET.get('title', '')
        query_year = request.GET.get('year', '')
        
        movies_list = Movie.objects.all()
        
        if query_title:
            movies_list = movies_list.filter(title__icontains=query_title)
        if query_year:
            movies_list = movies_list.filter(year=query_year)
        
        return render(request, 'movies.html', {
            'movies': movies_list,
            'query_title': query_title,
            'query_year': query_year,
            'count': movies_list.count()
        })
    except Exception as e:
        return render(request, 'movies.html', {'movies': [], 'count': 0, 'error': str(e)})

def member(request):
    """หน้าแสดงรายชื่อผู้จัดทำ"""
    return render(request, 'Member.html')

def movie_detail(request, pk):
    """หน้าแสดงรายละเอียดหนัง"""
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie_detail.html', {'movie': movie})

# --- ระบบจัดการหลังบ้าน (Admin Portal) ---

def admin_login_view(request):
    """หน้า Login สำหรับ Admin"""
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin_login.html', {'error': 'ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง'})
            
    return render(request, 'admin_login.html')

def admin_logout_view(request):
    """ออกจากระบบ Admin"""
    logout(request)
    return redirect('home')

@login_required(login_url='admin_login')
def admin_dashboard_view(request):
    """หน้า Dashboard แสดงสถิติและรายการหนังสำหรับจัดการ"""
    movies_list = Movie.objects.all().order_by('-created_at')
    total_movies = movies_list.count()
    
    # คำนวณคะแนนเฉลี่ยแบบพื้นฐาน
    avg_rating = 0
    if total_movies > 0:
        avg_rating = sum(float(m.rating) for m in movies_list) / total_movies
        
    return render(request, 'admin_dashboard.html', {
        'movies': movies_list,
        'total_movies': total_movies,
        'avg_rating': round(avg_rating, 1),
        'recent_movies': movies_list[:5]
    })

# --- ฟังก์ชันจัดการข้อมูลหนัง (CRUD) ---

@login_required(login_url='admin_login')
def movie_add(request):
    """เพิ่มหนังใหม่"""
    if request.method == 'POST':
        title = request.POST.get('title')
        year = request.POST.get('year')
        description = request.POST.get('description')
        image_url = request.POST.get('image_url')
        rating = request.POST.get('rating')
        genre = request.POST.get('genre', 'action')
        
        Movie.objects.create(
            title=title,
            year=year,
            description=description,
            image_url=image_url,
            rating=rating or 0.0,
            genre=genre
        )
        messages.success(request, f'เพิ่มหนัง "{title}" สำเร็จ!')
        return redirect('admin_dashboard')
    return redirect('admin_dashboard')

@login_required(login_url='admin_login')
def movie_edit(request, pk):
    """แก้ไขข้อมูลหนัง"""
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.title = request.POST.get('title')
        movie.year = request.POST.get('year')
        movie.description = request.POST.get('description')
        movie.image_url = request.POST.get('image_url')
        movie.rating = request.POST.get('rating')
        movie.genre = request.POST.get('genre', 'action')
        movie.save()
        messages.success(request, f'แก้ไขหนัง "{movie.title}" สำเร็จ!')
        return redirect('admin_dashboard')
    return redirect('admin_dashboard')

@login_required(login_url='admin_login')
def movie_delete(request, pk):
    """ลบหนัง"""
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        title = movie.title
        movie.delete()
        messages.success(request, f'ลบหนัง "{title}" สำเร็จ!')
        return redirect('admin_dashboard')
    return redirect('admin_dashboard')

def create_table_if_not_exists():
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS myapp_movie (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(200) NOT NULL,
                year INTEGER NOT NULL,
                description TEXT,
                image_url VARCHAR(200),
                rating DECIMAL(3,1) DEFAULT 0.0,
                genre VARCHAR(100) DEFAULT 'action', -- ต้องมีบรรทัดนี้
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
from django.db import models

# 1. สร้างตาราง Genre (ประเภทหนัง) แยกออกมา
class Genre(models.Model):
    name = models.CharField(max_length=50, verbose_name='ชื่อประเภท')

    class Meta:
        verbose_name = 'ประเภท'
        verbose_name_plural = 'ประเภท'

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name='ชื่อหนัง')
    year = models.IntegerField(verbose_name='ปี')
    description = models.TextField(blank=True, verbose_name='เรื่องย่อ')
    image_url = models.URLField(blank=True, verbose_name='URL รูปภาพ')
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0, verbose_name='คะแนน')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    trailer_url = models.URLField(blank=True, verbose_name='ลิงก์ตัวอย่างหนัง (YouTube)')
    
    # 2. เปลี่ยนมาใช้ ManyToManyField เชื่อมกับ Genre เพื่อให้เลือกได้หลายอัน
    genres = models.ManyToManyField(Genre, verbose_name='ประเภท')

    class Meta:
        verbose_name = 'ภาพยนตร์'
        verbose_name_plural = 'ภาพยนตร์'
        ordering = ['-year', 'title']

    def __str__(self):
        return f'{self.title} ({self.year})'
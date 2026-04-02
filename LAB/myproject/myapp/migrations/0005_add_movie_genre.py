# Generated manually to fix missing genre column

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0004_genre_remove_movie_genre_movie_genres'),
    ]

    operations = [
        migrations.AddField(
            model_name='movie',
            name='genre',
            field=models.CharField(
                choices=[
                    ('action', 'Action'),
                    ('adventure', 'Adventure'),
                    ('superhero', 'Superhero'),
                    ('sci-fi', 'Sci-Fi'),
                    ('fantasy', 'Fantasy'),
                    ('comedy', 'Comedy'),
                ],
                default='action',
                max_length=100,
                verbose_name='ประเภท'
            ),
        ),
    ]

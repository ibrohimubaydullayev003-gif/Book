from django.db import models

# Create your models here.
class Books(models.Model):
    COLORS=(
        ('blue', 'BLUE'),
        ('white', 'WHITE'),
        ('black', 'BLACK'),
        ('read', 'READ')
    )
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    pages = models.IntegerField()
    year = models.CharField(max_length=100)
    color = models.CharField(max_length=100, choices=COLORS)
    price = models.IntegerField()
    photo = models.ImageField(upload_to='book_photos/', default='book_photos/defalut.png')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'
        db_table = 'Books'
        ordering = ['-id']
from django.contrib import admin
from .models import Books
# Register your models here.

class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'year', 'price']
    list_filter = ['title', 'author', 'year']
    search_fields = ['title', 'author']


admin.site.register(Books, BookAdmin)

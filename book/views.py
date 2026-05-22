from django.shortcuts import render
from .models import Books


def book_list(request):
    books = Books.objects.all()
   
    return render(request, 'book/list.html', context={'books': books})


def book_detail(request, pk):
    book = Books.objects.filter(pk=pk).first()
    
    return render(request, 'book/detail.html', context={'book': book})


def book_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        pages = request.POST.get('pages')
        year = request.POST.get('year')
        color = request.POST.get('color')
        price = request.POST.get('price')
        photo = request.FILES.get('photo')

        Books.objects.create(title=title, author=author, pages=pages, year=year, color=color, price=price, photo=photo)

        

    return render(request, 'book/create.html')
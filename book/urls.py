from django.urls import path
from .views import * 

urlpatterns = [
    path('list/', book_list),
    path('detail/<int:pk>', book_detail),
    path('create/', book_create)
   
]
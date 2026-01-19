from django.urls import path
from .views import get_book_detail, init_books

urlpatterns = [
    # Đưa dòng 'init/' lên TRƯỚC dòng '<str:book_id>/'
    path('init/', init_books), 
    
    # Dòng này phải để dưới cùng, vì nó "bắt" tất cả các chuỗi còn lại
    path('<str:book_id>/', get_book_detail), 
]
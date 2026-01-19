from django.urls import path
from .views import list_books, add_to_cart, init_data

urlpatterns = [
    path('books/', list_books), # Đường dẫn: /api/books/
    path('cart/<str:cart_id>/add/<str:book_id>/', add_to_cart), # Đường dẫn: /api/cart/...
    path('init/', init_data), # Đường dẫn tạo dữ liệu mẫu
]
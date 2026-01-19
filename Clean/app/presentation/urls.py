from django.urls import path
from .views import list_books, add_to_cart, init_data

urlpatterns = [
    path("books/", list_books),
    path("cart/<str:cart_id>/add/<str:book_id>/", add_to_cart),
    path("init/", init_data),
]
from django.urls import path
from .views import add_to_cart, init_cart

urlpatterns = [
    path('<str:cart_id>/add/<str:book_id>/', add_to_cart),
    path('init/', init_cart),
]
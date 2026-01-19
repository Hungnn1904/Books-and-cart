from django.urls import path
from .views import get_customer_detail, init_customer

urlpatterns = [
    path('init/', init_customer), # Đưa cái này lên ĐẦU
    path('<str:customer_id>/', get_customer_detail), 
]
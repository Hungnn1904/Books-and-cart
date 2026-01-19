from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Customer
import json

# API 1: Xem chi tiết khách hàng (Service khác có thể gọi vào đây)
def get_customer_detail(request, customer_id):
    cus = get_object_or_404(Customer, id=customer_id)
    return JsonResponse({
        "id": cus.id,
        "userName": cus.userName,
        "phoneNumber": cus.phoneNumber
    })

# API 2: Tạo nhanh dữ liệu mẫu để test
@csrf_exempt
def init_customer(request):
    # Tạo user mẫu nếu chưa có
    cus, created = Customer.objects.get_or_create(
        userName="nguyenvanhung",
        defaults={
            "password": "hashed_password_123",
            "phoneNumber": "0987654321",
            "dob": "1999-09-09"
        }
    )
    return JsonResponse({
        "message": "Customer initialized", 
        "customer_id": cus.id,
        "user_name": cus.userName
    })
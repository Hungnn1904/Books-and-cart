import requests
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Cart, CartItem
import json

# URL của Book Service (đang chạy port 8001)
BOOK_SERVICE_URL = "http://book_service:8000/api/books"

@csrf_exempt
def add_to_cart(request, cart_id, book_id):
    if request.method == 'POST':
        # BƯỚC 1: Gọi sang Book Service để kiểm tra sách có tồn tại không
        try:
            response = requests.get(f"{BOOK_SERVICE_URL}/{book_id}/")
            if response.status_code != 200:
                return JsonResponse({"error": "Book not found in Book Service"}, status=404)
            
            # Lấy dữ liệu sách từ service bên kia
            book_data = response.json()
        except:
             return JsonResponse({"error": "Cannot connect to Book Service"}, status=503)

        # BƯỚC 2: Nếu sách OK, lưu vào DB của Cart Service
        cart = get_object_or_404(Cart, id=cart_id)
        
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            book_id=book_id, # Lưu ID string
            defaults={"quantity": 1}
        )
        
        if not created:
            item.quantity += 1
            item.save()

        return JsonResponse({
            "message": "Added to cart", 
            "book_title": book_data['title'], # Lấy tên từ Book Service
            "price": book_data['price']       # Lấy giá từ Book Service
        })
    
    return JsonResponse({"error": "Method not allowed"}, status=405)

# API tạo Cart nhanh để test
def init_cart(request):
    c, _ = Cart.objects.get_or_create(customer_id="khach-hang-1")
    return JsonResponse({"cart_id": c.id})
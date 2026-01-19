from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from app.usecases.cart_service import CartService
from app.infrastructure.repositories import CartRepository, BookRepository
from app.infrastructure.models import BookModel, CartModel, CustomerModel
import json

# API: Lấy danh sách sách (dùng trực tiếp Model cho nhanh ở view đọc)
def list_books(request):
    data = list(BookModel.objects.values('id', 'title', 'price', 'stock'))
    return JsonResponse(data, safe=False)

# API: Thêm vào giỏ (Clean Architecture flow)
@csrf_exempt
def add_to_cart(request, cart_id, book_id):
    if request.method == 'POST':
        # Dependency Injection thủ công
        cart_repo = CartRepository()
        book_repo = BookRepository()
        service = CartService(cart_repo, book_repo)
        
        try:
            service.add_to_cart(cart_id, book_id, quantity=1)
            return JsonResponse({"message": "Added to cart successfully via Clean Arch"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "Method not allowed"}, status=405)

# API: Init data để test
def init_data(request):
    cus, _ = CustomerModel.objects.get_or_create(
        userName="clean_user",
        defaults={"password":"123", "phoneNumber":"111", "dob":"2000-01-01"}
    )
    cart, _ = CartModel.objects.get_or_create(customer=cus)
    b1, _ = BookModel.objects.get_or_create(title="Clean Code", defaults={"author":"Uncle Bob", "price":50, "stock":10})
    
    return JsonResponse({
        "cart_id": cart.id,
        "book_id": b1.id
    })
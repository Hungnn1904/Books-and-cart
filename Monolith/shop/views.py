from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Cart, CartItem, Customer
import json

# API 1: Lấy danh sách sách
def list_books(request):
    # Lấy tất cả sách và chuyển thành list dictionary
    books = list(Book.objects.values('id', 'title', 'author', 'price', 'stock'))
    return JsonResponse(books, safe=False)

# API 2: Thêm vào giỏ hàng (Bỏ qua CSRF để test dễ dàng bằng Postman/Curl)
@csrf_exempt
def add_to_cart(request, cart_id, book_id):
    if request.method == 'POST':
        # Kiểm tra tồn tại
        cart = get_object_or_404(Cart, id=cart_id)
        book = get_object_or_404(Book, id=book_id)
        
        # Lấy số lượng từ body (mặc định là 1 nếu không gửi)
        quantity = 1
        try:
            if request.body:
                body = json.loads(request.body)
                quantity = int(body.get('quantity', 1))
        except:
            pass

        # Tạo hoặc cập nhật CartItem
        # LƯU Ý QUAN TRỌNG: Đã bỏ dòng "id": ... để Model tự sinh UUID
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            book=book,
            defaults={
                "quantity": quantity
            }
        )
        
        if not created:
            item.quantity += quantity
            item.save()

        return JsonResponse({
            "message": "Added to cart successfully",
            "item_id": item.id,
            "current_quantity": item.quantity,
            "book": book.title
        })
    
    return JsonResponse({"error": "Only POST method is allowed"}, status=405)

# API 3: Tạo nhanh Customer và Cart (để test)
@csrf_exempt
def init_data(request):
    # Tạo Customer mẫu
    cus, _ = Customer.objects.get_or_create(
        userName="nguyenvanhung",
        defaults={
            "password": "123",
            "phoneNumber": "0987654321",
            "dob": "2000-01-01"
        }
    )
    # Tạo Cart cho Customer này
    cart, _ = Cart.objects.get_or_create(customer=cus)
    
    # Tạo Book mẫu
    book1, _ = Book.objects.get_or_create(
        title="Django for Beginners",
        defaults={"author": "William", "price": 100.0, "stock": 50}
    )
    book2, _ = Book.objects.get_or_create(
        title="Clean Architecture",
        defaults={"author": "Robert Martin", "price": 200.0, "stock": 20}
    )
    
    return JsonResponse({
        "message": "Data initialized",
        "cart_id": cart.id,
        "book1_id": book1.id,
        "book2_id": book2.id
    })
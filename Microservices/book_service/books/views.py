from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Book

# API nội bộ để Cart Service gọi check thông tin
def get_book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return JsonResponse({
        "id": book.id,
        "title": book.title,
        "price": book.price,
        "stock": book.stock
    })

# API tạo sách nhanh để test
def init_books(request):
    b1, _ = Book.objects.get_or_create(title="Microservices Patterns", defaults={"author":"Chris", "price":50.0, "stock":10})
    return JsonResponse({"message": "Books initialized", "book_id": b1.id})
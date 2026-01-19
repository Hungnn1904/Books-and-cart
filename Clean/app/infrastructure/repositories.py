from .models import CartModel, CartItemModel, BookModel

class CartRepository:
    def get_cart(self, cart_id):
        return CartModel.objects.get(id=cart_id)

    def add_item(self, cart_model, book_model, quantity):
        item, created = CartItemModel.objects.get_or_create(
            cart=cart_model,
            book=book_model,
            defaults={
                "quantity": quantity
            }
        )
        if not created:
            item.quantity += quantity
            item.save()
        return item

class BookRepository:
    def get_book(self, book_id):
        return BookModel.objects.get(id=book_id)
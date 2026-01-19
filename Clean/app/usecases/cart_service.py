class CartService:
    def __init__(self, cart_repo, book_repo):
        self.cart_repo = cart_repo
        self.book_repo = book_repo

    def add_to_cart(self, cart_id, book_id, quantity=1):
        # Logic nghiệp vụ nằm ở đây
        cart = self.cart_repo.get_cart(cart_id)
        book = self.book_repo.get_book(book_id)
        
        # Gọi repo để lưu xuống DB
        self.cart_repo.add_item(cart, book, quantity)
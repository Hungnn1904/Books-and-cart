class CustomerEntity:
    def __init__(self, id, userName, phoneNumber, dob):
        self.id = id
        self.userName = userName
        self.phoneNumber = phoneNumber
        self.dob = dob

class BookEntity:
    def __init__(self, id, title, author, price, stock):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock

class CartEntity:
    def __init__(self, id, customer_id, created_at):
        self.id = id
        self.customer_id = customer_id
        self.created_at = created_at
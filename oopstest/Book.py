class Book:
    title=None
    isbn_number=None
    price=None

    def set_values(self,title,number,price):
        self.title=title
        self.isbn_number=number
        self.price=price

    def get_info(self):
        print("Book Info")
        print("title-",self.title,"ISBN:",self.isbn_number,"Price:",self.price)


book_obj=Book()

title=input("Enter Title:")
number=int(input("ISBN Number:"))
price=float(input("Price:"))

book_obj.set_values(title,number,price)

book_obj.get_info()

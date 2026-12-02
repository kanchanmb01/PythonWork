class Book:
    bookid=None
    name=None
    price=None
    author=None

    #Default constructor
    def __init__(self):
        print("I am in default constructor")

    #Parameterised constructor
    def __init__(self,bookid,name,price,author):
        self.bookid=bookid
        self.name=name
        self.price=price
        self.author=author

    def print_book_details(self):
        print("Book details--")
        print("id=",self.bookid,"\t name=",self.name,"\t price=",self.price,"\t author=",self.author)

    
bookObj=Book(121,"Guide",250,"xyz")

bookObj.print_book_details()



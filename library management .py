class Book: # parent 
    def __init__(self, author,title) :
        self.author = author
        self.title = title
    def display_info(self) :
        print(f"Author: { self.author}, Title: {self.title}")


class EBook(Book):
    def __init__(self, author, title, file_size):
        super().__init__(author, title)
        self.size = file_size
    def display_info(self):
        print(f" Ebook info:  Author: { self.author}, Title: {self.title}, File Size:{self.size}MB")


class PhysicalBook(Book):
    def __init__(self, author, title, weight):
        super().__init__(author, title)
        self.weight = weight
    def display_info(self):
                print(f" Ebook info:  Author: { self.author}, Title: {self.title}, File weight:{self.weight}gram")


class Library():
    def __init__(self):
         self.books = []
 
    def add_book(self, book_obj):
         self.books.append(book_obj)
   
    def remove_book(self,book_no):
         try:
              removed_books = self.books.pop(book_no - 1)
              print(f"Book {removed_books.title} removed! ")
         except:
              print("Error! Book No doesn't exist!.")
              
    def show_all(self) -> None:
         print("-"* 70)
         for index,book in enumerate(self.books):
              print(f"Book No. {index + 1}")
              book.display_info()
              print("-"* 70)



def user_input(user_lib):
     while True:
          print("----choose the option----")
          print(" 1:EBook \n 2: Physical Book\n 3:Display all books \n 4:Remove book \n5:Quit")
          choice = input("Select: ")
          if choice == "5":
               break

          if choice == "1":
               title= input("Enter Book Title: ")
               author= input("Enter Auther: ")
               size= input("Enter file size(MBs)")
               new_book = EBook(author, title , size)
               user_lib.add_book(new_book)
       
          elif choice == "2":
               title= input("Enter Book Title: ")
               author= input("Enter Auther: ")
               weight= int(input("Enter book weight(g):"))
               new_book = PhysicalBook(author, title, weight)
               user_lib.add_book(new_book)  
         
          elif choice == "3":
               user_lib.show_all()
          
          elif choice == "4":
               if len(user_lib.books) != 0:   
                    choice = input("Enter book no. you want to remove.")
                    try:
                         book_no = int(choice)
                         if book_no > len(user_lib.books):
                              print("You entered the wrong book Number.")    
                         else:
                                   user_lib.remove_book(book_no)
                    except ValueError:
                         print("invalid option")
                    except Exception:
                         print("Something went wrong.")
               else:
                    print("Library is empty.")

lib = Library()
lib.add_book(EBook("Robert C. Martin", "Clean Code", "25"))
lib.add_book(PhysicalBook("Umera Ahmad", "Peer-e-Kamil", 450))
lib.add_book(EBook("Ala Hazrat","Hadaiq-e-Bakhshish", "300"))
user_input(lib)
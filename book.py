

class Book:
    def __init__(self,book_id,title,author,page_num):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.page_num=page_num
        self.statement= "available"

    def __str__(self):
        # Nesnenin okunabilir bir metin temsilini döndürür.
        return (f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, "
                f"Page number: {self.page_num}, Statement: {self.statement}")



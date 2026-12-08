from abc import ABC, abstractmethod

class Printable(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def print_info(self):
        pass

class Book(Printable):
    def __init__(self, no_pages, title, author):
        super().__init__()
        self.no_pages=no_pages
        self.title=title
        self.author=author

    def print_info(self):
        return f"Book with title: {self.title} by {self.author} contains {self.no_pages} pages."


book=Book(250,'Procesi','Franz Kafka')
print(book.print_info())
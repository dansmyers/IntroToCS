"""
Demnonstrate OOP concepts by creating objects that represent books with a title, author, price, and genre
"""

class Book:
    """
    Class that represents a Book with title, author, and price
    """
  
    def __init__(self, new_title, new_author, new_price, new_genre):
        self.title = new_title
        self.author = new_author
        self.price = new_price
        self.genre = new_genre

    def __str__(self):
        return f'{self.title} by {self.author}. {self.price} ({self.genre})'


### Main
pnp = Book('Pride and Prejudice', 'Jane Austen', 9.99, 'Romance')
dracula = Book('Dracula', 'Bram Stoker', 4.99, 'Horror')

print(pnp)
print(dracula)

# Exercise 1: Magic Methods (The Book Class)

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # TODO: Implement __len__ to return the number of pages

    # TODO: Implement __eq__ to compare two books by title and author

    # TODO: Implement __str__ for a nice string representation

# Test your class
b1 = Book("The Hobbit", "Tolkien", 295)
b2 = Book("The Hobbit", "Tolkien", 295)
b3 = Book("1984", "Orwell", 328)

# print(len(b1))  # Should print 295
# print(b1 == b2) # Should print True
# print(b1 == b3) # Should print False

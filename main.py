"""
Simple FastAPI Online Book Library Application
This creates a basic API to manage a book inventory
"""

from fastapi import FastAPI

# Create FastAPI instance
app = FastAPI(
    title="Online Book Library",
    description="A simple FastAPI application that manages a book inventory",
    version="1.0.0"
)

'''
Create a list of dictionaries to represent book store inventory
'''
book_store_inventory = [
    {"id": 1, "title": "Book 1", "author": "Author 1", "price": 10.99, "quantity": 5},
    {"id": 2, "title": "Book 2", "author": "Author 2", "price": 12.99, "quantity": 3},
    {"id": 3, "title": "Book 3", "author": "Author 3", "price": 15.99, "quantity": 7},
]

@app.get("/message")
async def read_message():
    return {"message": "Welcome to the Online Book Library"}

'''
Create an endpoint to get the list of books in the inventory
'''
@app.get("/books")
async def get_books():
    return {"books": book_store_inventory}

'''
Create an endpoint to add a new book to the inventory
'''
@app.post("/books")
async def add_book(book: dict):
    book_store_inventory.append(book)
    return {"message": "Book added successfully", "book": book}

'''
Create an endpoint to update a specific book in the inventory
The endpoint requires a book id and a complete updated book dictionary
'''
@app.put("/books/{book_id}")
async def update_book(book_id: int, updated_book: dict):
    for index, book in enumerate(book_store_inventory):
        if book.get("id") == book_id:
            # Keep the path id as the source of truth for the updated entry.
            updated_book["id"] = book_id
            book_store_inventory[index] = updated_book
            return {"message": "Book updated successfully", "book": updated_book}

    return {"message": "Book not found", "book_id": book_id}

'''
Create an endpoint to delete a specific book in the inventory
The endpoint requires a book id from the user and deletes that particular dictionary
'''
@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    for index, book in enumerate(book_store_inventory):
        if book.get("id") == book_id:
            deleted_book = book_store_inventory.pop(index)
            return {"message": "Book deleted successfully", "book": deleted_book}

    return {"message": "Book not found", "book_id": book_id}



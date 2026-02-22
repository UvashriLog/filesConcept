import json
# Task 1 — Read the inventory
with open (r"C:\Users\Dell\VS\fileConcept\inventory.json", "r") as file:
 inventory = json.load(file)

print(f"Total number of books currently in inventory: {len(inventory)}")

# Task 2 — Add a new book to the inventory
new_book = {
    "title": "Atomic Habits","author": "James Clear","price": 14.99,"in_stock": True
}
inventory.append(new_book)

with open(r"C:\Users\Dell\VS\fileConcept\inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)
print("New book added to inventory.")


# Task 3 — Display the inventory
with open(r"C:\Users\Dell\VS\fileConcept\inventory.json", "r") as file:
    updated_inventory = json.load(file)

for book in updated_inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']:.2f}")
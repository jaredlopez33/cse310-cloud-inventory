from datetime import datetime, timezone
import firebase_admin
from firebase_admin import credentials, firestore
from google.cloud.firestore_v1.base_query import FieldFilter

KEY_FILE = "serviceAccountKey.json"
COLLECTION_NAME = "inventory_items"


def initialize_firestore():
    """Initializes the Firebase Admin SDK and returns a Firestore client."""
    if not firebase_admin._apps:
        cred = credentials.Certificate(KEY_FILE)
        firebase_admin.initialize_app(cred)
    return firestore.client()


def add_item(db):
    """Inserts a new inventory document into the Cloud Firestore collection."""
    print("\n--- Add Cloud Inventory Item ---")
    name = input("Item name: ").strip()
    category = input("Category: ").strip()
    try:
        price = float(input("Unit price ($): "))
        quantity = int(input("Quantity: "))
        if price < 0 or quantity < 0:
            print("Price and quantity must be non-negative.")
            return
    except ValueError:
        print("Invalid numeric input.")
        return

    doc_data = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    doc_ref = db.collection(COLLECTION_NAME).document()
    doc_ref.set(doc_data)
    print(f"Saved to Firestore with ID: {doc_ref.id}")


def list_items(db):
    """Retrieves and displays all documents from the Firestore collection."""
    print("\n--- Cloud Inventory Items ---")
    docs = db.collection(COLLECTION_NAME).stream()
    count = 0
    for doc in docs:
        data = doc.to_dict()
        count += 1
        print(
            f"ID: {doc.id} | Name: {data.get('name')} | "
            f"Category: {data.get('category')} | Price: ${data.get('price', 0):.2f} | "
            f"Qty: {data.get('quantity')}"
        )
    if count == 0:
        print("No items found in cloud database.")


def filter_by_category(db):
    """Queries documents in Firestore filtered by a specific category."""
    category = input("\nEnter category to filter: ").strip()
    query = db.collection(COLLECTION_NAME).where(
        filter=FieldFilter("category", "==", category)
    )
    results = list(query.stream())

    if not results:
        print(f"No items found in category '{category}'.")
        return

    print(f"\n--- Items in '{category}' ---")
    for doc in results:
        data = doc.to_dict()
        print(
            f"ID: {doc.id} | {data.get('name')} "
            f"(${data.get('price', 0):.2f}, Qty: {data.get('quantity')})"
        )


def update_item(db):
    """Updates quantity and price for an existing document ID in Firestore."""
    doc_id = input("\nEnter Document ID to update: ").strip()
    doc_ref = db.collection(COLLECTION_NAME).document(doc_id)
    if not doc_ref.get().exists:
        print("Document ID not found.")
        return

    try:
        new_qty = int(input("New quantity: "))
        new_price = float(input("New price ($): "))
        if new_qty < 0 or new_price < 0:
            print("Values cannot be negative.")
            return
    except ValueError:
        print("Invalid numeric input.")
        return

    doc_ref.update({
        "quantity": new_qty,
        "price": new_price,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    })
    print("Document updated in Cloud Firestore.")


def delete_item(db):
    """Deletes a document by ID from the Firestore collection."""
    doc_id = input("\nEnter Document ID to delete: ").strip()
    doc_ref = db.collection(COLLECTION_NAME).document(doc_id)
    if not doc_ref.get().exists:
        print("Document ID not found.")
        return

    doc_ref.delete()
    print("Document deleted from Cloud Firestore.")


def show_summary(db):
    """Calculates total distinct items, total units, and total inventory value."""
    docs = list(db.collection(COLLECTION_NAME).stream())
    total_docs = len(docs)
    total_units = 0
    total_value = 0.0

    for doc in docs:
        data = doc.to_dict()
        qty = int(data.get("quantity", 0))
        price = float(data.get("price", 0.0))
        total_units += qty
        total_value += qty * price

    print("\n--- Cloud Inventory Summary ---")
    print(f"Total Documents : {total_docs}")
    print(f"Total Units     : {total_units}")
    print(f"Inventory Value : ${total_value:.2f}")


def main():
    """Runs the main interactive console menu for Cloud Firestore."""
    db = initialize_firestore()
    while True:
        print("\n=== Cloud Databases (Firebase Firestore) ===")
        print("1. Add Item")
        print("2. List All Items")
        print("3. Filter Items by Category")
        print("4. Update Item")
        print("5. Delete Item")
        print("6. View Inventory Summary")
        print("0. Exit")

        option = input("Choose an option: ").strip()
        if option == "1":
            add_item(db)
        elif option == "2":
            list_items(db)
        elif option == "3":
            filter_by_category(db)
        elif option == "4":
            update_item(db)
        elif option == "5":
            delete_item(db)
        elif option == "6":
            show_summary(db)
        elif option == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
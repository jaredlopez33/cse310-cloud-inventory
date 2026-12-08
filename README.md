# Overview

As a software engineer, I am building practical cloud-backed applications to deepen my understanding of distributed data storage, server-side querying, and remote state synchronization.

This project is a Python command-line inventory management application (`cloud_inventory.py`) integrated with **Google Firebase Cloud Firestore**. Users interact with a menu-driven console interface to add new inventory items, list all stored records, filter items by category, update stock quantities and prices, delete items by document ID, and view aggregate inventory metrics (total documents, total units, and total inventory value). To run the program, place a valid Firebase service account key (`serviceAccountKey.json`) in the project directory, install the `firebase-admin` dependency, and execute `cloud_inventory.py` from a terminal.

My purpose for writing this software is to gain hands-on experience connecting a Python application to a hosted NoSQL cloud database, managing service account authentication securely, and performing structured CRUD and query operations against live cloud data.

[Software Demo Video](https://drive.google.com/file/d/16tteTwdLtZpHDIceBfg0k-wLSA0crLW5/view?usp=sharing)

# Cloud Database

This project uses **Google Firebase Cloud Firestore**, a serverless, document-oriented NoSQL database hosted in the cloud that provides real-time updates and flexible schema support across collections and documents.

The database is organized around a top-level collection named `inventory_items`. Each document inside `inventory_items` represents a single inventory item with an auto-generated document ID and the following fields:
- `name` (string): Name of the inventory item.
- `category` (string): Category label used for filtering items.
- `price` (number): Unit price of the item.
- `quantity` (number): Available stock count for the item.
- `updated_at` (string): ISO-8601 UTC timestamp recorded when the item is created or updated.

# Development Environment

The project was developed using **Visual Studio Code** with **Windows PowerShell** on Windows, alongside the **Firebase Console** to provision and inspect the Cloud Firestore database and service account credentials. Git (with a `.gitignore` file) was used to keep local credentials such as `serviceAccountKey.json` out of source control.

The application is written in **Python** and uses the following libraries and modules:
- `firebase-admin` (`firebase_admin.credentials` and `firebase_admin.firestore`) to authenticate and communicate with Cloud Firestore.
- `google.cloud.firestore_v1.base_query.FieldFilter` for category equality queries.
- Standard library modules `datetime` and `timezone` for generating UTC timestamps.

# Useful Websites

- [Firebase Cloud Firestore Documentation](https://firebase.google.com/docs/firestore)
- [Firebase Admin Python SDK Documentation](https://firebase.google.com/docs/admin/setup)

# Future Work

- Add support for searching items by name or partial keyword matches in addition to category filtering.
- Implement environment variable support (such as `GOOGLE_APPLICATION_CREDENTIALS`) as an alternative to a local JSON key file path.
- Add automated unit and integration tests for input validation, query filtering, and inventory summary calculations.
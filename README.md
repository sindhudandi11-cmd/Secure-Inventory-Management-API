# Secure Inventory Management API

## Overview
A RESTful backend API built with Flask and PostgreSQL that manages inventory items and stock levels.

## Technologies Used
- **Backend:** Python, Flask
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **API Style:** RESTful

## Features
- List all inventory items
- Add new items to inventory
- Get low-stock alerts using SQL queries
- Full CRUD operations with JSON responses

## Endpoints

### 1. GET /items
Returns all items in the inventory.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "quantity": 5,
    "price": 899.99,
    "category_id": 1
  }
]
```

### 2. POST /items
Add a new item to inventory.

**Request Body:**
```json
{
  "name": "Mouse",
  "quantity": 50,
  "price": 29.99,
  "category_id": 1
}
```

### 3. GET /low-stock
Get items with quantity less than 10 (alerts for reordering).

**Response:**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "quantity": 5,
    "price": 899.99,
    "status": "LOW STOCK - Reorder needed!"
  }
]
```

## How to Run

1. Activate virtual environment:
```bash
   venv\Scripts\activate
```

2. Run the Flask app:
```bash
   python app.py
```

3. Server will start at: `http://localhost:5000`

## Database Schema

**Categories Table**
- id (Primary Key)
- name (String)

**Items Table**
- id (Primary Key)
- name (String)
- quantity (Integer)
- price (Float)
- category_id (Foreign Key)

## Key Skills Demonstrated
✅ Python backend development  
✅ Flask REST API design  
✅ PostgreSQL database management  
✅ SQL queries and filtering  
✅ Database relationships (Foreign Keys)  
✅ JSON API responses  
✅ Error handling  
✅ Database schema design
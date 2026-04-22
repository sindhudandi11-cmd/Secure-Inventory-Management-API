from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Create Flask app
app = Flask(__name__)

# Database connection string
DATABASE_URL = "postgresql://postgres:postgres123@localhost/inventory_db"

# Create engine and session
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()

# Define the Category table
class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

# Define the Item table
class Item(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    category_id = Column(Integer, nullable=False)

# Create tables if they don't exist
Base.metadata.create_all(engine)

# ENDPOINT 1: GET /items (List all items)
@app.route('/items', methods=['GET'])
def get_items():
    session = Session()
    try:
        items = session.query(Item).all()
        items_data = [
            {
                'id': item.id,
                'name': item.name,
                'quantity': item.quantity,
                'price': item.price,
                'category_id': item.category_id
            }
            for item in items
        ]
        return jsonify(items_data), 200
    finally:
        session.close()

# ENDPOINT 2: POST /items (Add a new item)
@app.route('/items', methods=['POST'])
def create_item():
    session = Session()
    try:
        data = request.get_json()
        
        # Validate input
        if not data or 'name' not in data or 'quantity' not in data or 'price' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Create new item
        new_item = Item(
            name=data['name'],
            quantity=data['quantity'],
            price=data['price'],
            category_id=data.get('category_id', 1)
        )
        
        session.add(new_item)
        session.commit()
        
        return jsonify({
            'id': new_item.id,
            'name': new_item.name,
            'quantity': new_item.quantity,
            'price': new_item.price,
            'category_id': new_item.category_id
        }), 201
    except Exception as e:
        session.rollback()
        return jsonify({'error': str(e)}), 400
    finally:
        session.close()

# ENDPOINT 3: GET /low-stock (Using SQL filtering - shows items running low)
@app.route('/low-stock', methods=['GET'])
def get_low_stock():
    session = Session()
    try:
        # Query items with quantity less than 10
        low_stock_items = session.query(Item).filter(Item.quantity < 10).all()
        
        items_data = [
            {
                'id': item.id,
                'name': item.name,
                'quantity': item.quantity,
                'price': item.price,
                'status': 'LOW STOCK - Reorder needed!' if item.quantity < 5 else 'Getting low'
            }
            for item in low_stock_items
        ]
        
        return jsonify(items_data), 200
    finally:
        session.close()

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'API is running!'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
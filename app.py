from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import os
from dotenv import load_dotenv
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

app = Flask(__name__)
# Configure CORS to allow all origins during development
CORS(app, resources={
    r"/api/*": {
        "origins": "*",  # Allow all origins
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization", "Accept"],
        "expose_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }
})

# MongoDB connection with error handling
try:
    logger.info("Attempting to connect to MongoDB...")
    connection_string = "mongodb+srv://dhanu:6Knn5YBD0cc2a7C6@clustor-personal.bjwvu.mongodb.net/"
    client = MongoClient(connection_string)
    # Test the connection
    client.admin.command('ping')
    logger.info("Successfully connected to MongoDB!")
except Exception as e:
    logger.error(f"Error connecting to MongoDB: {e}")
    raise

db = client['pawsome_pets']
pets_collection = db['pets']
pet_products_collection = db['pet_products']
purchases_collection = db['purchases']

# Initialize database with sample data
def init_db():
    try:
        # Initialize pets collection
        if pets_collection.count_documents({}) == 0:
            sample_pets = [
                {
                    "name": "Golden Retriever Puppy",
                    "price": 25000,
                    "image": "https://via.placeholder.com/300",
                    "category": "Dogs",
                    "description": "Purebred Golden Retriever puppy, 8 weeks old. Vaccinated and dewormed. Great family pet."
                },
                {
                    "name": "Persian Cat Kitten",
                    "price": 18000,
                    "image": "https://via.placeholder.com/300",
                    "category": "Cats",
                    "description": "Beautiful Persian kitten, 10 weeks old. Vaccinated and litter trained. Perfect for families."
                },
                {
                    "name": "African Grey Parrot",
                    "price": 35000,
                    "image": "https://via.placeholder.com/300",
                    "category": "Birds",
                    "description": "Intelligent African Grey Parrot, 6 months old. Hand-tamed and can speak basic words."
                },
                {
                    "name": "Discus Fish Pair",
                    "price": 5000,
                    "image": "https://via.placeholder.com/300",
                    "category": "Fish",
                    "description": "Beautiful pair of Discus fish. Healthy and vibrant colors. Perfect for aquarium enthusiasts."
                }
            ]
            pets_collection.insert_many(sample_pets)

        # Initialize pet_products collection
        if pet_products_collection.count_documents({}) == 0:
            sample_products = [
                {
                    "name": "Premium Dog Food",
                    "price": 1200,
                    "image": "https://via.placeholder.com/300",
                    "category": "Dog Supplies",
                    "description": "High-quality dog food with balanced nutrition for adult dogs.",
                    "stock": 50
                },
                {
                    "name": "Cat Scratching Post",
                    "price": 2500,
                    "image": "https://via.placeholder.com/300",
                    "category": "Cat Supplies",
                    "description": "Multi-level cat tree with scratching posts and toys.",
                    "stock": 30
                },
                {
                    "name": "Bird Cage Deluxe",
                    "price": 3500,
                    "image": "https://via.placeholder.com/300",
                    "category": "Bird Supplies",
                    "description": "Spacious bird cage with multiple perches and feeding stations.",
                    "stock": 20
                },
                {
                    "name": "Aquarium Filter System",
                    "price": 1800,
                    "image": "https://via.placeholder.com/300",
                    "category": "Fish Supplies",
                    "description": "Advanced filtration system for aquariums up to 50 gallons.",
                    "stock": 40
                }
            ]
            pet_products_collection.insert_many(sample_products)
    except Exception as e:
        print(f"Error initializing database: {e}")
        raise

# Routes
@app.route('/api/pets', methods=['GET'])
def get_pets():
    pets = list(pets_collection.find())
    # Convert ObjectId to string for JSON serialization
    for pet in pets:
        pet['_id'] = str(pet['_id'])
    return jsonify(pets)

@app.route('/api/pets/<category>', methods=['GET'])
def get_pets_by_category(category):
    pets = list(pets_collection.find({'category': category}))
    for pet in pets:
        pet['_id'] = str(pet['_id'])
    return jsonify(pets)

@app.route('/api/pets', methods=['POST'])
def add_pet():
    pet_data = request.json
    result = pets_collection.insert_one(pet_data)
    return jsonify({'message': 'Pet added successfully', 'id': str(result.inserted_id)})

@app.route('/api/pets/<pet_id>', methods=['PUT'])
def update_pet(pet_id):
    pet_data = request.json
    pets_collection.update_one(
        {'_id': ObjectId(pet_id)},
        {'$set': pet_data}
    )
    return jsonify({'message': 'Pet updated successfully'})

@app.route('/api/pets/<pet_id>', methods=['DELETE'])
def delete_pet(pet_id):
    pets_collection.delete_one({'_id': ObjectId(pet_id)})
    return jsonify({'message': 'Pet deleted successfully'})

# Routes for pet products
@app.route('/api/products', methods=['GET'])
def get_products():
    products = list(pet_products_collection.find())
    for product in products:
        product['_id'] = str(product['_id'])
    return jsonify(products)

@app.route('/api/products/<category>', methods=['GET'])
def get_products_by_category(category):
    products = list(pet_products_collection.find({'category': category}))
    for product in products:
        product['_id'] = str(product['_id'])
    return jsonify(products)

@app.route('/api/products', methods=['POST'])
def add_product():
    product_data = request.json
    result = pet_products_collection.insert_one(product_data)
    return jsonify({'message': 'Product added successfully', 'id': str(result.inserted_id)})

@app.route('/api/products/<product_id>', methods=['PUT'])
def update_product(product_id):
    product_data = request.json
    pet_products_collection.update_one(
        {'_id': ObjectId(product_id)},
        {'$set': product_data}
    )
    return jsonify({'message': 'Product updated successfully'})

@app.route('/api/products/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    pet_products_collection.delete_one({'_id': ObjectId(product_id)})
    return jsonify({'message': 'Product deleted successfully'})

# Routes for purchases
@app.route('/api/purchases', methods=['GET'])
def get_purchases():
    purchases = list(purchases_collection.find())
    for purchase in purchases:
        purchase['_id'] = str(purchase['_id'])
        purchase['purchase_date'] = purchase['purchase_date'].isoformat()
    return jsonify(purchases)

@app.route('/api/purchases', methods=['POST'])
def create_purchase():
    try:
        logger.info("Received purchase request")
        logger.debug(f"Request data: {request.json}")
        
        purchase_data = request.json
        if not purchase_data:
            logger.error("No data provided in request")
            return jsonify({'error': 'No data provided'}), 400

        # Validate required fields
        required_fields = ['customer_name', 'email', 'phone', 'items']
        for field in required_fields:
            if field not in purchase_data:
                logger.error(f"Missing required field: {field}")
                return jsonify({'error': f'Missing required field: {field}'}), 400

        # Validate items
        if not isinstance(purchase_data['items'], list) or len(purchase_data['items']) == 0:
            logger.error("Items must be a non-empty list")
            return jsonify({'error': 'Items must be a non-empty list'}), 400

        # Process each item
        processed_items = []
        total_amount = 0

        for item in purchase_data['items']:
            try:
                logger.debug(f"Processing item: {item}")
                # Validate item fields
                if not all(k in item for k in ['type', 'item_id', 'name', 'price', 'quantity']):
                    logger.error(f"Missing required fields in item: {item}")
                    return jsonify({'error': 'Each item must have type, item_id, name, price, and quantity'}), 400

                # Convert item_id to ObjectId if it's a valid MongoDB ID
                try:
                    item_id = ObjectId(item['item_id'])
                except:
                    logger.warning(f"Invalid ObjectId for item_id: {item['item_id']}, using as string")
                    item_id = item['item_id']

                # Update stock for products
                if item['type'] == 'product':
                    try:
                        result = pet_products_collection.update_one(
                            {'_id': item_id},
                            {'$inc': {'stock': -item['quantity']}}
                        )
                        if result.modified_count == 0:
                            logger.warning(f"Could not update stock for product {item_id}")
                    except Exception as e:
                        logger.error(f"Error updating stock for product {item_id}: {e}")

                # Add to processed items
                processed_items.append({
                    'type': item['type'],
                    'item_id': str(item_id),
                    'name': item['name'],
                    'price': float(item['price']),
                    'quantity': int(item['quantity'])
                })
                total_amount += float(item['price']) * int(item['quantity'])

            except Exception as e:
                logger.error(f"Error processing item: {e}")
                return jsonify({'error': f'Error processing item: {str(e)}'}), 400

        # Create purchase record
        purchase_record = {
            'customer_name': purchase_data['customer_name'],
            'email': purchase_data['email'],
            'phone': purchase_data['phone'],
            'items': processed_items,
            'total_amount': total_amount,
            'purchase_date': datetime.utcnow()
        }

        logger.debug(f"Attempting to insert purchase record: {purchase_record}")
        
        try:
            # Insert purchase record
            result = purchases_collection.insert_one(purchase_record)
            logger.info(f"Purchase recorded successfully with ID: {result.inserted_id}")

            # Verify the insertion
            inserted_purchase = purchases_collection.find_one({'_id': result.inserted_id})
            if not inserted_purchase:
                logger.error("Purchase was not found after insertion")
                return jsonify({'error': 'Failed to verify purchase insertion'}), 500

            logger.info(f"Verified purchase insertion: {inserted_purchase}")

            return jsonify({
                'message': 'Purchase recorded successfully',
                'id': str(result.inserted_id)
            }), 201

        except Exception as e:
            logger.error(f"Error inserting purchase record: {e}", exc_info=True)
            return jsonify({'error': f'Failed to insert purchase record: {str(e)}'}), 500

    except Exception as e:
        logger.error(f"Error in create_purchase: {e}", exc_info=True)
        return jsonify({'error': str(e)}), 500

@app.route('/api/purchases/<purchase_id>', methods=['GET'])
def get_purchase(purchase_id):
    purchase = purchases_collection.find_one({'_id': ObjectId(purchase_id)})
    if purchase:
        purchase['_id'] = str(purchase['_id'])
        purchase['purchase_date'] = purchase['purchase_date'].isoformat()
        return jsonify(purchase)
    return jsonify({'message': 'Purchase not found'}), 404

@app.route('/api/purchases/customer/<email>', methods=['GET'])
def get_customer_purchases(email):
    purchases = list(purchases_collection.find({'email': email}))
    for purchase in purchases:
        purchase['_id'] = str(purchase['_id'])
        purchase['purchase_date'] = purchase['purchase_date'].isoformat()
    return jsonify(purchases)

# Add a health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    try:
        # Test MongoDB connection
        client.admin.command('ping')
        return jsonify({'status': 'healthy', 'database': 'connected'}), 200
    except Exception as e:
        return jsonify({'status': 'unhealthy', 'error': str(e)}), 500

@app.route('/api/test-db', methods=['GET'])
def test_db():
    try:
        # Test all collections
        collections = {
            'pets': pets_collection.count_documents({}),
            'products': pet_products_collection.count_documents({}),
            'purchases': purchases_collection.count_documents({})
        }
        return jsonify({
            'status': 'success',
            'collections': collections,
            'message': 'Database collections are accessible'
        })
    except Exception as e:
        logger.error(f"Error testing database: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500

@app.route('/api/test-purchases', methods=['GET'])
def test_purchases():
    try:
        # Test purchases collection specifically
        purchase_count = purchases_collection.count_documents({})
        sample_purchase = purchases_collection.find_one()
        
        return jsonify({
            'status': 'success',
            'purchase_count': purchase_count,
            'sample_purchase': str(sample_purchase) if sample_purchase else None,
            'collection_name': purchases_collection.name,
            'database_name': db.name
        })
    except Exception as e:
        logger.error(f"Error testing purchases collection: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000) 
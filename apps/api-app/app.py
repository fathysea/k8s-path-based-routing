from flask import Flask, jsonify, request
import os
import json

app = Flask(__name__)

# Sample data
users = [
    {"id": 1, "name": "John Doe", "email": "john@example.com"},
    {"id": 2, "name": "Jane Smith", "email": "jane@example.com"},
    {"id": 3, "name": "Bob Johnson", "email": "bob@example.com"}
]

products = [
    {"id": 1, "name": "Laptop", "price": 999.99, "category": "Electronics"},
    {"id": 2, "name": "Phone", "price": 599.99, "category": "Electronics"},
    {"id": 3, "name": "Book", "price": 29.99, "category": "Education"}
]

@app.route('/')
def api_info():
    return jsonify({
        "service": "api-service",
        "message": "RESTful API Service",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "path": "/api",
        "version": "1.0.0",
        "endpoints": {
            "users": "/users - GET all users, POST new user",
            "user": "/users/<id> - GET specific user",
            "products": "/products - GET all products",
            "product": "/products/<id> - GET specific product",
            "health": "/health - Health check"
        }
    })

@app.route('/users', methods=['GET', 'POST'])
def handle_users():
    if request.method == 'GET':
        return jsonify({
            "service": "api-service",
            "pod": os.environ.get('HOSTNAME', 'unknown'),
            "data": users,
            "count": len(users)
        })
    elif request.method == 'POST':
        new_user = request.get_json()
        new_user['id'] = len(users) + 1
        users.append(new_user)
        return jsonify({
            "service": "api-service",
            "message": "User created successfully",
            "user": new_user
        }), 201

@app.route('/users/<int:user_id>')
def get_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return jsonify({
            "service": "api-service",
            "pod": os.environ.get('HOSTNAME', 'unknown'),
            "user": user
        })
    return jsonify({"error": "User not found"}), 404

@app.route('/products')
def get_products():
    return jsonify({
        "service": "api-service",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "data": products,
        "count": len(products)
    })

@app.route('/products/<int:product_id>')
def get_product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return jsonify({
            "service": "api-service",
            "pod": os.environ.get('HOSTNAME', 'unknown'),
            "product": product
        })
    return jsonify({"error": "Product not found"}), 404

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "api-service",
        "pod": os.environ.get('HOSTNAME', 'unknown')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
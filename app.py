from flask import Flask,jsonify
import os

app=Flask(__name__)

# Grocery products
products = [
    {"id":1, "name": "Rice", "price":60},
    {"id":2, "name": "Milk", "price":30},
    {"id":3, "name": "sugar", "price":40},
    {"id":4, "name": "potatoes", "price":20},
    {"id":5, "name": "tamotoes", "price":50},
]
cart=[]
orders=[]

#home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to grocery store</h2>
    <p>Python Flask cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/orders">Place Order</a>
    """

#View Products
@app.route("/products")
def view_products():
    return jsonify(products)

#Add rice to cart
@app.route("/cart")
def app_cart():
    cart.append(products[0])
    return jsonify({
        "message": "Rice added to cart",
        "cart":cart
    })

#place order
@app.route("/orders")
def place_order():

    if not cart:
        return jsonify({"message":"cart is empty"})
    total=sum(item["price"] for item in cart)
    
    order={
        "order_id":len(orders) + 1,
        "total":total,
        "status": "order confirmed" 
    }
    
    orders.append(order)
    cart.clear()

    return jsonify(order)

#Run application
if __name__=="__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT",5000))
    )
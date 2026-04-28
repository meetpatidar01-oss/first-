from flask import Flask, render_template

app = Flask(__name__)

# Sample hotel menu
menu_items = [
    {"name": "Chicken Biryani", "price": 12.99, "category": "Main Course"},
    {"name": "Paneer Butter Masala", "price": 10.49, "category": "Main Course"},
    {"name": "Caesar Salad", "price": 6.99, "category": "Starters"},
    {"name": "Cold Coffee", "price": 3.99, "category": "Beverages"},
]

@app.route("/")
def menu():
    return render_template("menu.html", items=menu_items)

if __name__ == "__main__":
    app.run(debug=True)

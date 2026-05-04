from database import SessionLocal
from models import Product

# Crear sesión
db = SessionLocal()

# CREATE
def create_product(name, price, stock=0):
    product = Product(name=name, price=price, stock=stock)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

# READ (todos)
def get_products():
    return db.query(Product).all()

# READ (uno)
def get_product(id):
    return db.query(Product).filter(Product.id == id).first()

# UPDATE
def update_product(id, name=None, price=None, stock=None):
    product = get_product(id)

    if product:
        if name:
            product.name = name
        if price:
            product.price = price
        if stock is not None:
            product.stock = stock

        db.commit()
        return product

    return None

# DELETE
def delete_product(id):
    product = get_product(id)

    if product:
        db.delete(product)
        db.commit()
        return True

    return False
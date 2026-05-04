from database import engine
from models import Base
import crud

# Crear tablas
Base.metadata.create_all(bind=engine)

# CREATE
p1 = crud.create_product("Laptop", 1200.50, 5)
p2 = crud.create_product("Mouse", 25.99, 10)

# READ
print("Todos los productos:")
print(crud.get_products())

# READ uno
print("Producto con ID 1:")
print(crud.get_product(1))

# UPDATE
crud.update_product(1, price=1100, stock=8)
print("Producto actualizado:")
print(crud.get_product(1))

# DELETE
crud.delete_product(2)
print("Lista final:")
print(crud.get_products())

#to  connect the fastapi with the webserver , need to create the object of fastAPI
#if a client needs to access data from the server , the server has to accespt giving the data.also server will send data only by client acccess the api.

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app =FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)

## to create database structure(creating tables if it doesn't exist.)
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def main():
    return "Hello from rahul!"

products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=699.99),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99),
]

# to send something or access something, need to create a session right - so this is how we can access a session.
def get_db():
    db = session()
    try:
        yield db

    finally:
        db.close()    


def init_db():
    db = session()
    count = db.query(database_models.Product).count 

    if count == 0:
        for product in products:
            #need to convert the pydantic model into a dictionary, also we need to add the database_models
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

init_db()


#fetching all products
@app.get("/products")
def get_all_products(db : Session = Depends(get_db)):
    # db = session()
    # db.query()
    db_products = db.query(database_models.Product).all()
    return db_products

#fetching single product by id
@app.get("/product/{id}")
def get_product_by_id(id : int, db : Session = Depends(get_db)):

    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"

#adding a new product
@app.post("/products")
def add_product(product: Product, db : Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

#updating an existing product
@app.put("/products")
def update_product(id: int, product: Product, db : Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db.commit()
        return "Product Updated"
    else:    
        return "No Product found"    

#deleting a product
@app.delete("/products/{id}")
def delete_product(id : int, product : Product, db : Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully.."
    else:    
        return "No Product found"

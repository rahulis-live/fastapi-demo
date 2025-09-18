from pydantic import BaseModel

class Product(BaseModel):
    id : int
    name : str
    description : str
    price : float

    ##constructor
    #there is an easy way intead of constructor and that i usng pydantic
    # def __init__(self, id: int, name: str, description: str, price: float):
    #     self.id = id
    #     self.name = name
    #     self.description = description
    #     self.price = price

from dataclasses import dataclass

@dataclass
class ProductModel:
    keyProduct:str
    url:str 
    name:str 
    imageUrl:str 
    price:float
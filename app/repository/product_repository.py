from models.product_model import Product
from config.database import db

products_collections = db["products"]

class ProductRepository:
    
    def getAllProducts(self)->list[Product]:
        products = products_collections.find()
        return [Product(**product) for product in products]
    
    def getProductById(self, product_id: str)->Product:
        product = products_collections.find_one({"_id": product_id})
        if product:
            return Product(**product)
        return None
    
    def createProduct(self, data: dict)->Product:
        result = products_collections.insert_one(data)
        product = products_collections.find_one({"_id": result.inserted_id})
        return Product(**product)
    
product_repository = ProductRepository()
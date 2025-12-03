from repository.product_repository import product_repository


class ProductService:
    def get_all_products(self) -> list:
        # Proccess Input / Data (if any)
        return product_repository.getAllProducts()

    def get_product(self, product_id: str):
        return product_repository.getProductById(product_id)

    def create_product(self, data: dict):
        return product_repository.createProduct(data)
    

product_service = ProductService()
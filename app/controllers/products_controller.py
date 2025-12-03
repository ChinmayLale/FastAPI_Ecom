from utils.apiResponse import ApiResponse
from utils.apiError import ApiError
from services.product import product_service

class ProductController:

    
    def getAllProducts()->ApiResponse:
        try:
            products = product_service.get_all_products()
            return ApiResponse(200, "Products fetched", products).to_dict()
        except ApiError as e:
            return e.__dict__
        
    def getProductById(product_id: str)->ApiResponse:
        try:
            product = product_service.get_product(product_id)
            return ApiResponse(200, "Product fetched", product).to_dict()
        except ApiError as e:
            return e.__dict__
        
    def createProduct(data: dict)->ApiResponse:
        try:
            product = product_service.create_product(data)
            return ApiResponse(201, "Product created", product).to_dict()
        except ApiError as e:
            return e.__dict__
        

product_controller = ProductController()

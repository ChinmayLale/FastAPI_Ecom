from fastapi import APIRouter, Depends
from controllers.products_controller import product_controller
from middleware.auth import auth_middleware


router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", dependencies=[Depends(auth_middleware)])
async def get_all_products():
    return product_controller.getAllProducts()

@router.get("/{product_id}", dependencies=[Depends(auth_middleware)])
async def get_product(product_id: str):
    return product_controller.getProductById(product_id)

@router.post("/", dependencies=[Depends(auth_middleware)])
async def create_product(data: dict):
    return product_controller.createProduct(data)


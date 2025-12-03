from fastapi import FastAPI
from utils.apiResponse import ApiResponse
from routes.user_routes import router as user_router
from routes.product_routes import router as product_router
from utils.apiError import ApiError
from fastapi.responses import JSONResponse
from fastapi import Request

app = FastAPI()

@app.get('/ping')
async def ping():
    return ApiResponse(200, "pong", None).to_dict()

# User Router
app.include_router(user_router , prefix="/api/v1")

# Product Router
app.include_router(product_router , prefix="/api/v1")



# Global exception handler
@app.exception_handler(ApiError)
async def api_error_handler(request: Request, exc: ApiError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "status": exc.status_code,
            "error": exc.error,
            "message": exc.message
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

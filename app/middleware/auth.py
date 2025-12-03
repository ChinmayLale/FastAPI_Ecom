from fastapi import Request, HTTPException
from utils.apiError import ApiError



async def auth_middleware(request: Request):
    token = request.headers.get("Authorization")

    if not token:
        raise ApiError(
            status_code=401,
            message="Authorization token is missing",
            error="Unauthorized"
        )

    if token != "valid-token":
        raise ApiError(
            status_code=403,
            message="Invalid authorization token",
            error="Forbidden"
        )
    return True

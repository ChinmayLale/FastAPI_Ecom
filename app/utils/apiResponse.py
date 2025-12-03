from typing import Any

class ApiResponse:
    def __init__(self, status: int, message: str, data: Any = None, success: bool = True):
        self.status = status
        self.message = message
        self.data = data
        self.success = success

    def to_dict(self):
        return {
            "status": self.status,
            "message": self.message,
            "data": self.data,
            "success": self.success
        }

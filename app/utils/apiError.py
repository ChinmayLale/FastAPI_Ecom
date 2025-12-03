class ApiError(Exception):
    def __init__(self, status_code: int, message: str = "Something went wrong", error: str = "Unexpected Error"):
        super().__init__(message)
        self.status_code = status_code
        self.message = message
        self.error = error
        self.success = False

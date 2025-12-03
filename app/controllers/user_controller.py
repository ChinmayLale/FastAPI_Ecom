from services.user import user_service
from utils.apiResponse import ApiResponse

class UserController:

    def get_users(self):
        users = user_service.get_all_users()
        return ApiResponse(200, "Users fetched", users).to_dict()

    def get_user(self, user_id: str):
        user = user_service.get_user(user_id)
        return ApiResponse(200, "User fetched", user).to_dict()

    def create_user(self, data: dict):
        user = user_service.create_user(data)
        return ApiResponse(201, "User created", user).to_dict()
    
    


user_controller = UserController()

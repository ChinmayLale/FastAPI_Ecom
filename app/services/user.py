from repository.user_repository import user_repository

class UserService:

    def get_all_users(self):
        return user_repository.get_all()

    def get_user(self, user_id: str):
        return user_repository.get_by_id(user_id)

    def create_user(self, data: dict):
        return user_repository.create(data)

user_service = UserService()

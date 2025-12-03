from pymongo.errors import PyMongoError
from models.user_model import User
from utils.apiError import ApiError
from config.database import db
from bson import ObjectId

user_collection = db["users"]

class UserRepository:

    def get_by_id(self, user_id: str)->User:
        try:
            user = user_collection.find_one({"_id": ObjectId(user_id)})
            if not user:
                raise ApiError(404, "User not found", "NOT_FOUND")
            return User(**user)
        except PyMongoError as e:
            raise ApiError(500, "Database error", str(e))

    def create(self, data: dict):
        try:
            result = user_collection.insert_one(data)
            return user_collection.find_one({"_id": result.inserted_id})
        except PyMongoError as e:
            raise ApiError(500, "Database error", str(e))
        


user_repository = UserRepository()
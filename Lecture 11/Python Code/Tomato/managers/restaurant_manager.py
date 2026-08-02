from models.restaurant import Restaurant


class RestaurantManager:
    _instance = None

    def __init__(self):
        self.restaurants: list[Restaurant] = []

    @classmethod
    def get_instance(cls) -> "RestaurantManager":
        if cls._instance is None:
            cls._instance = RestaurantManager()
        return cls._instance

    def add_restaurant(self, restaurant: Restaurant) -> None:
        self.restaurants.append(restaurant)

    def search_by_location(self, location: str) -> list[Restaurant]:
        location_lower = location.lower()
        return [
            restaurant
            for restaurant in self.restaurants
            if restaurant.location.lower() == location_lower
        ]

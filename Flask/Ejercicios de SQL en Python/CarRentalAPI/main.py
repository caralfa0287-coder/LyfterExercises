from db import PgManager
from Repositories.users_repository import UserRepository
from Repositories.cars_repository import CarRepository
from Repositories.rentals_repository import RentalsRepository

db_manager = PgManager(
    db_name="postgres",
    user="postgres",
    password="Hilton220613@",
    host="localhost"
)

rentals_repo = RentalsRepository (db_manager)
rentals_repo.create(
    user_id= 49,
    car_id= 9
)


close_connection = db_manager.close_connection
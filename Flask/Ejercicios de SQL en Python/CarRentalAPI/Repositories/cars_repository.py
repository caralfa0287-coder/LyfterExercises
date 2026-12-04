class CarRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def format_car(self, car_record):
        return {
            "id":car_record[0],
            "brand": car_record[1],
            "model": car_record[2],
            "manufacturing_year": car_record[3],
            "car_status": car_record[4],
        }

    def get_all(self):
        try:
            results = self.db_manager.execute_query(
                "SELECT id, brand, model, manufacturing_year, car_status FROM lyfter_car_rental.cars;"
            )
            formatted_results = [self.format_car(result) for result in results]
            return formatted_results
        except Exception as error:
            print("Error getting all cars from the database: ", error)
            return False

    def create(self, brand, model, manufacturing_year, car_status):
        try:
            results = self.db_manager.execute_query(
                "INSERT INTO lyfter_car_rental.cars (brand, model, manufacturing_year, car_status) VALUES (%s, %s, %s, %s) RETURNING id, brand, model, manufacturing_year, car_status;",
                (brand, model, manufacturing_year, car_status)
            )

            formatted_result = self.format_car(results[0])
            print("Car inserted successfully")
            return formatted_result
        
        except Exception as error:
            print("Error inserting a car into the database: ", error)
            return False

    def get_by_filter(self, filters=None):
            try:
                query = """
                SELECT id, brand, model, manufacturing_year, car_status
                FROM lyfter_car_rental.cars
                """
                conditions = []
                params = []
                allowed_columns = [
                    "id",
                    "brand",
                    "model",    
                    "manufacturing_year",
                    "car_status"
                    ]
                if filters:
                    for column, value in filters.items():
                        if column not in allowed_columns:
                            raise ValueError(
                            f"Invalid filter: {column}"
                            )
                    conditions.append(f"{column} = %s")
                    params.append(value)
                if conditions:
                    query += " WHERE " + " AND ".join(conditions)
                query += ";"
                results = self.db_manager.execute_query(
                    query,
                    tuple(params)
                )
            
                if not results:
                    return ("No cars found with the specified filters.")
                
                formatted_results = [
                    self._format_car(car) for car in results
                ]
                return formatted_results
                
        
            except Exception as error:
                print("Error getting cars from the database: ", error)
                return False

    def update(self, _id, brand, model, manufacturing_year, car_status):
        try:
            self.db_manager.execute_query(
                "UPDATE lyfter_car_rental.cars SET (brand, model, manufacturing_year, car_status) = (%s, %s, %s, %s) WHERE id = %s",
                (brand, model, manufacturing_year, car_status, _id),
            )
            print("Car updated successfully")
            return True
        except Exception as error:
            print("Error updating a car from the database: ", error)
            return False
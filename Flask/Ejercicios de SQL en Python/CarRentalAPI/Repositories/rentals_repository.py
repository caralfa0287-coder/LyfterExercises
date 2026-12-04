class RentalsRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def format_rental(self, rental_record):
        return {
            "id":rental_record[0],
            "user_id": rental_record[1],
            "car_id": rental_record[2],
            "rental_status": rental_record[3],
        }

    def get_all(self):
        try:
            results = self.db_manager.execute_query(
                "SELECT id, user_id, car_id, rental_date, rental_status FROM lyfter_car_rental.rentals;"
            )
            formatted_results = [self.format_rental(result) for result in results]
            return formatted_results
        except Exception as error:
            print("Error getting all rentals from the database: ", error)
            return False

    
    def create(self, user_id, car_id):
        try:
            self.db_manager.execute_query(
                """
                SELECT id
                FROM lyfter_car_rental.users
                WHERE id = %s AND account_status = 'Active';
                """,
                (user_id,)
            )

            user = self.db_manager.cursor.fetchone()

            if not user:
                raise ValueError("User does not exist or is inactive")

            self.db_manager.execute_query(
                """
                SELECT id
                FROM lyfter_car_rental.cars
                WHERE id = %s AND car_status = 'Available'
                FOR UPDATE;
                """,
                (car_id,)
            )

            car = self.db_manager.cursor.fetchone()

            if not car:
                raise ValueError("Car does not exist or is unavailable")

            results = self.db_manager.execute_query(
                """
                INSERT INTO lyfter_car_rental.rentals
                (user_id, car_id, rental_status)
                VALUES (%s, %s, %s)
                RETURNING id, user_id, car_id, rental_status;
                """,
                (user_id, car_id, "Active")
            )

            self.db_manager.execute_query(
                """
                UPDATE lyfter_car_rental.cars
                SET car_status = 'Rented'
                WHERE id = %s;
                """,
                (car_id,)
            )

            print("Rental created successfully")

            return results[0]

        except Exception as error:
            print("Error creating rental:", error)
            return False


    def get_by_filter(self, filters=None):
            try:
                query = """
                SELECT id, user_id, car_id, rental_date, rental_status
                FROM lyfter_car_rental.rentals
                """
                conditions = []
                params = []
                allowed_columns = [
                    "id",
                    "user_id",
                    "car_id",   
                    "rental_date",
                    "rental_status"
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
                    return ("No rentals found with the specified filters.")
                
                formatted_results = [
                    self._format_rental(rental) for rental in results
                ]
                return formatted_results
                
        
            except Exception as error:
                print("Error getting rentals from the database: ", error)
                return False

    def update(self, _id, user_id, car_id, rental_date, rental_status):
        try:
            self.db_manager.execute_query(
                "UPDATE lyfter_car_rental.rentals SET (user_id, car_id, rental_date, rental_status) = (%s, %s, %s, %s) WHERE id = %s",
                (user_id, car_id, rental_date, rental_status, _id),
            )
            print("Rental updated successfully")
            return True
        except Exception as error:
            print("Error updating a rental from the database: ", error)
            return False
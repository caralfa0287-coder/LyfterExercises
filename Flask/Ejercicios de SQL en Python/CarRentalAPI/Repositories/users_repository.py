class UserRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def _format_user(self, user_record):
        return {
            "id": user_record[0],
            "name": user_record[1],
            "email": user_record[2],
            "username": user_record[3],
            "birth_date": user_record[4],
            "account_status": user_record[5],
        }

    def get_all(self):
        try:
            results = self.db_manager.execute_query(
                "SELECT id, name, email, username, password, birth_date, account_status FROM lyfter_car_rental.users;"
            )
            formatted_results = [self._format_user(result) for result in results]
            return formatted_results
        except Exception as error:
            print("Error getting all users from the database: ", error)
            return False

    def create(self, name, email, username, password, birth_date):
        try:
            results = self.db_manager.execute_query(
            """
            INSERT INTO lyfter_car_rental.users
            (name, email, username, password, birth_date, account_status)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id, name, email, username, birth_date, account_status;
            """,
            (name, email, username, password, birth_date, "Active")
        
        )

            formatted_result = self._format_user(results[0])
            print("User inserted successfully")
            return formatted_result

        except Exception as error:
            print("Error creating a user: ", error
                )
            return False

    def get_by_filter(self, filters=None):
        try:
            query = """
            SELECT id, name, email, username, password, birth_date, account_status
            FROM lyfter_car_rental.users
            """
            conditions = []
            params = []
            allowed_columns = [
                "id",
                "name",
                "email",
                "username",
                "password",
                "birth_date",
                "account_status"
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
                return ("No users found with the specified filters.")
            
            formatted_results = [
                self._format_user(user) for user in results
            ]
            return formatted_results
            
    
        except Exception as error:
            print("Error getting users from the database: ", error)
            return False

    def update(self, _id, name, email, username, password, birth_date, account_status):
        try:
            self.db_manager.execute_query(
                "UPDATE lyfter_car_rental.users SET (name, email, username, password, birth_date, account_status) = (%s, %s, %s, %s, %s, %s) WHERE id = %s",
                (name, email, username, password, birth_date, account_status, _id),
            )
            print("User updated successfully")
            return True
        except Exception as error:
            print("Error updating a user from the database: ", error)
            return False
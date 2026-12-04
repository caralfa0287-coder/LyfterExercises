CREATE TABLE lyfter_car_rental.rentals (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    user_id BIGINT NOT NULL,
    car_id BIGINT NOT NULL,

    rental_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    rental_status VARCHAR(20) NOT NULL,

    CONSTRAINT rentals_user_fk
    FOREIGN KEY (user_id)
    REFERENCES lyfter_car_rental.users(id),

    CONSTRAINT rentals_car_fk
    FOREIGN KEY (car_id)
    REFERENCES lyfter_car_rental.cars(id),

    CONSTRAINT rentals_status_check
    CHECK (rental_status IN ('Active', 'Returned', 'Cancelled'))
);

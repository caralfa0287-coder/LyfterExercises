DO $$
DECLARE
    v_rental_id BIGINT := 2;
    v_car_id BIGINT;
BEGIN

    SELECT car_id
    INTO v_car_id
    FROM lyfter_car_rental.rentals
    WHERE id = v_rental_id
    AND rental_status = 'Active'
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION
            'The rental does not exist or has already been completed.';
    END IF;

    UPDATE lyfter_car_rental.rentals
    SET rental_status = 'Returned'
    WHERE id = v_rental_id;

    UPDATE lyfter_car_rental.cars
    SET car_status = 'Available'
    WHERE id = v_car_id;

END $$;

COMMIT;
DO $$
DECLARE
    v_user_id BIGINT := 4;
    v_car_id BIGINT := 7;
    v_user_status VARCHAR(20);
    v_car_status VARCHAR(20);
BEGIN

    SELECT account_status
    INTO v_user_status
    FROM lyfter_car_rental.users
    WHERE id = v_user_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'The user does not exist';
    END IF;

    IF v_user_status <> 'Active' THEN
        RAISE EXCEPTION 'The user is not active.';
    END IF;

    SELECT car_status
    INTO v_car_status
    FROM lyfter_car_rental.cars
    WHERE id = v_car_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'The car does not exist';
    END IF;

    IF v_car_status <> 'Available' THEN
        RAISE EXCEPTION 'The car is not Available';
    END IF;

    INSERT INTO lyfter_car_rental.rentals (
        user_id,
        car_id,
        rental_status
    )
    VALUES (
        v_user_id,
        v_car_id,
        'Active'
    );

    UPDATE lyfter_car_rental.cars
    SET car_status = 'Rented'
    WHERE id = v_car_id;

END $$;

COMMIT;

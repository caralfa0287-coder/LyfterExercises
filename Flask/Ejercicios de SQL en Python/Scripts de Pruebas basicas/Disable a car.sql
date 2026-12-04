-- HABILITAR EL ESTADO DISABLED
-- ============================================
ALTER TABLE lyfter_car_rental.cars
DROP CONSTRAINT cars_status_check;

ALTER TABLE lyfter_car_rental.cars
ADD CONSTRAINT cars_status_check
CHECK (
    car_status IN (
        'Available',
        'Rented',
        'Maintenance',
        'Disabled'
    )
);

-- DESHABILITAR UN AUTOMOVIL
-- ============================================

DO $$
DECLARE
    v_car_id BIGINT := 1;
    v_car_status VARCHAR(20);
BEGIN

    SELECT car_status
    INTO v_car_status
    FROM lyfter_car_rental.cars
    WHERE id = v_car_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'The car does not exist';
    END IF;

    IF v_car_status = 'Rented' THEN
        RAISE EXCEPTION
            'You cannot disable a rented car.';
    END IF;

    UPDATE lyfter_car_rental.cars
    SET car_status = 'Disabled'
    WHERE id = v_car_id;

END $$;
CREATE TABLE lyfter_car_rental.cars (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(100) NOT NULL,
    manufacturing_year INTEGER NOT NULL,
    car_status VARCHAR(20) NOT NULL,

    -- Validar el año de fabricación
    CONSTRAINT cars_year_check
    CHECK (manufacturing_year BETWEEN 2020 AND 2026),

    -- Validar los estados permitidos
    CONSTRAINT cars_status_check
    CHECK (car_status IN ('Available', 'Rented', 'Maintenance'))
);

INSERT INTO lyfter_car_rental.cars (brand, model, manufacturing_year, car_status) VALUES
  ('Toyota', 'Tacoma', '2021', 'Available'),
  ('Ford', 'Focus', '2026', 'Rented'),
  ('Chevrolet', 'Malibu', '2025', 'Available'),
  ('Honda', 'Accord', '2022', 'Maintenance'),
  ('Dodge', 'Grand Caravan', '2026', 'Maintenance'),
  ('Nissan', 'Pathfinder', '2023', 'Rented');

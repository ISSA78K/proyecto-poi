CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE puntos (
    id SERIAL PRIMARY KEY,
    nombre TEXT,
    descripcion TEXT,
    categoria TEXT,
    ubicacion GEOGRAPHY(Point, 4326)
);

INSERT INTO puntos (nombre, descripcion, categoria, ubicacion)
VALUES
('Parque Central', 'Lugar turístico', 'cultural', ST_MakePoint(-90.5133, 14.6349)),
('Gasolinera Uno', 'Servicio 24h', 'servicio', ST_MakePoint(-90.52, 14.63)),
('Museo Nacional', 'Historia', 'cultural', ST_MakePoint(-90.51, 14.62)),
('Restaurante X', 'Comida típica', 'gastronomico', ST_MakePoint(-90.50, 14.61)),
('Hospital Y', 'Emergencias', 'salud', ST_MakePoint(-90.49, 14.60));

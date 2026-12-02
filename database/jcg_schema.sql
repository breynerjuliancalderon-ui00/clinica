-- Script DDL para la base de datos clinica_salud_integral (PostgreSQL)
-- Ficha: 3312744 - Caso de estudio Clínica Salud Integral

-- 1. Tabla de Especialidades
CREATE TABLE IF NOT EXISTS jcg_especialidades (
    id_especialidad SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

-- 2. Tabla de Médicos
CREATE TABLE IF NOT EXISTS jcg_medicos (
    id_medico SERIAL PRIMARY KEY,
    identificacion VARCHAR(20) UNIQUE NOT NULL,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    correo VARCHAR(100),
    id_especialidad INT REFERENCES jcg_especialidades(id_especialidad) ON DELETE RESTRICT,
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

-- 3. Tabla de Pacientes
CREATE TABLE IF NOT EXISTS jcg_pacientes (
    id_paciente SERIAL PRIMARY KEY,
    identificacion VARCHAR(20) UNIQUE NOT NULL,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE,
    telefono VARCHAR(20),
    correo VARCHAR(100),
    direccion VARCHAR(200),
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

-- 4. Tabla de Citas
CREATE TABLE IF NOT EXISTS jcg_citas (
    id_cita SERIAL PRIMARY KEY,
    id_paciente INT REFERENCES jcg_pacientes(id_paciente) ON DELETE CASCADE,
    id_medico INT REFERENCES jcg_medicos(id_medico) ON DELETE CASCADE,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    motivo TEXT,
    estado VARCHAR(20) DEFAULT 'PROGRAMADA'
);

-- 5. Tabla de Consultas (Relación 1:1 con Cita)
CREATE TABLE IF NOT EXISTS jcg_consultas (
    id_consulta SERIAL PRIMARY KEY,
    id_cita INT UNIQUE REFERENCES jcg_citas(id_cita) ON DELETE CASCADE,
    fecha DATE NOT NULL,
    motivo TEXT,
    diagnostico TEXT,
    observaciones TEXT,
    tratamiento TEXT
);

-- 6. Tabla de Usuarios para Autenticación JWT
CREATE TABLE IF NOT EXISTS jcg_usuarios (
    id_usuario SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    rol VARCHAR(20) DEFAULT 'ADMIN'
);

-- 7. Datos Semilla de Prueba (Seeders)
INSERT INTO jcg_especialidades (nombre, descripcion, estado) VALUES
('Medicina General', 'Atención médica primaria y preventiva', 'ACTIVO'),
('Pediatría', 'Atención médica integral para niños', 'ACTIVO'),
('Odontología', 'Salud oral y tratamientos dentales', 'ACTIVO'),
('Cardiología', 'Enfermedades del corazón y sistema circulatorio', 'ACTIVO'),
('Dermatología', 'Tratamiento de la piel', 'ACTIVO')
ON CONFLICT DO NOTHING;

INSERT INTO jcg_medicos (identificacion, nombres, apellidos, telefono, correo, id_especialidad, estado) VALUES
('10101010', 'Carlos', 'Gómez', '3101234567', 'carlos.gomez@clinica.com', 1, 'ACTIVO'),
('20202020', 'María', 'López', '3207654321', 'maria.lopez@clinica.com', 2, 'ACTIVO'),
('30303030', 'Juan', 'Rodríguez', '3159876543', 'juan.rodriguez@clinica.com', 4, 'ACTIVO')
ON CONFLICT DO NOTHING;

INSERT INTO jcg_pacientes (identificacion, nombres, apellidos, fecha_nacimiento, telefono, correo, direccion, estado) VALUES
('10987654', 'Ana', 'Martínez', '1995-05-15', '3001112233', 'ana.martinez@email.com', 'Calle 10 # 5-20', 'ACTIVO'),
('10987655', 'Pedro', 'Ramírez', '1988-11-20', '3014445566', 'pedro.ramirez@email.com', 'Carrera 15 # 8-45', 'ACTIVO')
ON CONFLICT DO NOTHING;

INSERT INTO jcg_citas (id_paciente, id_medico, fecha, hora, motivo, estado) VALUES
(1, 1, '2026-09-10', '08:00:00', 'Chequeo general de rutina', 'PROGRAMADA'),
(1, 3, '2026-09-12', '10:30:00', 'Evaluación cardiológica', 'PROGRAMADA'),
(2, 2, '2026-09-15', '09:00:00', 'Consulta pediátrica de control', 'PROGRAMADA')
ON CONFLICT DO NOTHING;

INSERT INTO jcg_consultas (id_cita, fecha, motivo, diagnostico, observaciones, tratamiento) VALUES
(1, '2026-09-10', 'Chequeo general de rutina', 'Paciente sano con signos vitales normales', 'Mantener dieta balanceada', 'Multivitamínico diario por 30 días')
ON CONFLICT DO NOTHING;

-- Usuario de prueba para JWT (Password: admin123)
INSERT INTO jcg_usuarios (username, password, rol) VALUES
('admin', 'admin123', 'ADMIN')
ON CONFLICT DO NOTHING;

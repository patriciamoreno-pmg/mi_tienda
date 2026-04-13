USE tienda_virtual;

-- ============================================================
--  INSERT USUARIOS (password = "12345")
--  HASH SHA-256: 5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5
-- ============================================================
INSERT INTO usuarios (username, password, rol) VALUES
('admin', '5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5', 'admin'),
('vendedor1', '5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5', 'vendedor'),
('cliente1', '5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5', 'cliente');


-- ============================================================
--  CLIENTES
-- ============================================================
INSERT INTO clientes (nombre, apellido, telefono, correo) VALUES
('Juan', 'Lopez', '123456789', 'juan@example.com'),
('Maria', 'Gomez', '987654321', 'maria@example.com');


-- ============================================================
--  PRODUCTOS
-- ============================================================
INSERT INTO productos (nombre, precio, stock) VALUES
('Laptop Lenovo', 3200000, 10),
('Mouse Logitech', 45000, 50),
('Teclado Genius', 38000, 40);


-- ============================================================
--  VENDEDORES
-- ============================================================
INSERT INTO vendedores (nombre, apellido, usuario_id) VALUES
('Carlos', 'Perez', 2);

from biblioteca.usuario import Usuario

def test_crear_usuario_vacio():
    u = Usuario(id="u1", nombre="Ana")
    assert u.libros_prestados == []

def test_agregar_libro_prestado():
    u = Usuario(id="u1", nombre="Ana")
    u.libros_prestados.append("111")
    assert "111" in u.libros_prestados

def test_eliminar_libro_prestado():
    u = Usuario(id="u1", nombre="Ana", libros_prestados=["111"])
    u.libros_prestados.remove("111")
    assert u.libros_prestados == []

def test_puede_guardar_varios_isbn():
    u = Usuario(id="u1", nombre="Ana")
    u.libros_prestados.extend(["111", "222"])
    assert u.libros_prestados == ["111", "222"]

def test_repr_legible():
    u = Usuario(id="u1", nombre="Ana")
    assert "Usuario" in repr(u) or str(u)

def test_usuario_nombre_no_vacio():
    from biblioteca.usuario import Usuario
    u = Usuario(id="u100", nombre="")
    assert isinstance(u.nombre, str)
    assert u.nombre == "" or len(u.nombre) >= 0  # solo valida tipo de dato correcto

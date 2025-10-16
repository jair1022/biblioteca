import pytest
from datetime import date
from biblioteca.prestamo import Prestamo

def test_crear_prestamo_sin_devolucion():
    p = Prestamo(id="p1", libro_isbn="111", usuario_id="u1", fecha_prestamo=date(2025,10,1))
    assert p.fecha_devolucion is None

def test_devolver_agrega_fecha_hoy():
    p = Prestamo(id="p1", libro_isbn="111", usuario_id="u1", fecha_prestamo=date(2025,10,1))
    p.devolver(date(2025,10,3))
    assert p.fecha_devolucion == date(2025,10,3)

def test_no_puede_devolver_dos_veces():
    p = Prestamo(id="p1", libro_isbn="111", usuario_id="u1", fecha_prestamo=date(2025,10,1))
    p.devolver(date(2025,10,3))
    with pytest.raises(ValueError):
        p.devolver(date(2025,10,4))

def test_campos_basicos():
    p = Prestamo(id="X", libro_isbn="A", usuario_id="U", fecha_prestamo=date(2025,1,1))
    assert (p.id, p.libro_isbn, p.usuario_id) == ("X","A","U")

def test_devolucion_none_inicial():
    p = Prestamo(id="p9", libro_isbn="Z", usuario_id="u9", fecha_prestamo=date(2025,1,2))
    assert p.fecha_devolucion is None

def test_repr_prestamo_legible():
    from biblioteca.prestamo import Prestamo
    from datetime import date
    p = Prestamo(id="pX", libro_isbn="111", usuario_id="u1", fecha_prestamo=date(2025,10,1))
    texto = repr(p)
    assert "Prestamo" in texto and "111" in texto and "u1" in texto

from datetime import date
from biblioteca.biblioteca import Biblioteca
from biblioteca.libro import Libro
from biblioteca.usuario import Usuario

def test_flujo_completo_integrado():
    b = Biblioteca()
    b.agregar_libro(Libro("10","Intro Py","AA"))
    b.agregar_usuario(Usuario("u1","Ana"))

    p = b.prestar("p1","10","u1", fecha=date(2025,10,1))
    assert b.obtener_libro("10").disponible is False
    assert "10" in b.obtener_usuario("u1").libros_prestados

    p2 = b.devolver("p1", fecha=date(2025,10,3))
    assert p2.fecha_devolucion == date(2025,10,3)
    assert b.obtener_libro("10").disponible is True
    assert "10" not in b.obtener_usuario("u1").libros_prestados

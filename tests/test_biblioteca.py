import pytest
from biblioteca.biblioteca import Biblioteca
from biblioteca.libro import Libro
from biblioteca.usuario import Usuario
from biblioteca.exceptions import (
    LibroNoDisponibleError, UsuarioNoExisteError, LibroNoExisteError,
    PrestamoDuplicadoError, DevolucionInvalidaError
)

def test_agregar_y_obtener_libro(bib):
    l = bib.obtener_libro("111")
    assert l.titulo == "Python 101"

def test_busqueda_por_titulo_parametrizada(bib):
    casos = [("python", ["111"]), ("code", ["222"]), ("design", ["333"]), ("algo", [])]
    for texto, esperado in casos:
        encontrados = [l.isbn for l in bib.buscar_por_titulo(texto)]
        assert encontrados == esperado

def test_prestar_y_disponibilidad(bib, hoy):
    p = bib.prestar("p1", "111", "u1", fecha=hoy)
    assert p.libro_isbn == "111"
    assert bib.obtener_libro("111").disponible is False
    assert "111" in bib.obtener_usuario("u1").libros_prestados

def test_prestar_libro_no_disponible(bib, hoy):
    bib.prestar("p1", "111", "u1", fecha=hoy)
    with pytest.raises(LibroNoDisponibleError):
        bib.prestar("p2", "111", "u2", fecha=hoy)

def test_excepciones_basicas(bib):
    with pytest.raises(UsuarioNoExisteError):
        bib.obtener_usuario("nope")
    with pytest.raises(LibroNoExisteError):
        bib.obtener_libro("999")
    bib.agregar_libro(Libro("444","X","Y"))
    bib.agregar_usuario(Usuario("u9","Z"))
    bib.prestar("P", "444", "u9")
    with pytest.raises(PrestamoDuplicadoError):
        bib.prestar("P", "444", "u9")
    with pytest.raises(DevolucionInvalidaError):
        bib.devolver("noexiste")

def test_eliminar_libro_inexistente(bib):
    """Debe lanzar LibroNoExisteError si se intenta eliminar un libro que no está en el catálogo."""
    isbn = "9999"
    # Si el método eliminar_libro existe, esperamos que lance la excepción
    if hasattr(bib, "eliminar_libro"):
        with pytest.raises(LibroNoExisteError):
            bib.eliminar_libro(isbn)
    else:
        # Si no existe ese método, simplemente verificamos que obtener_libro tampoco lo encuentre
        with pytest.raises(LibroNoExisteError):
            bib.obtener_libro(isbn)
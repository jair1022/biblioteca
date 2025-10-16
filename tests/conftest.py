import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

import pytest
from datetime import date
from biblioteca.biblioteca import Biblioteca
from biblioteca.libro import Libro
from biblioteca.usuario import Usuario

@pytest.fixture
def bib():
    b = Biblioteca()
    b.agregar_libro(Libro(isbn="111", titulo="Python 101", autor="Guido"))
    b.agregar_libro(Libro(isbn="222", titulo="Clean Code", autor="Martin"))
    b.agregar_libro(Libro(isbn="333", titulo="Domain-Driven Design", autor="Evans"))
    b.agregar_usuario(Usuario(id="u1", nombre="Ana"))
    b.agregar_usuario(Usuario(id="u2", nombre="Luis"))
    return b

@pytest.fixture
def hoy():
    return date(2025, 10, 1)

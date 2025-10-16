from __future__ import annotations
from typing import Dict, List
from datetime import date
from .libro import Libro
from .usuario import Usuario
from .prestamo import Prestamo
from .exceptions import (
    LibroNoDisponibleError,
    UsuarioNoExisteError,
    LibroNoExisteError,
    PrestamoDuplicadoError,
    DevolucionInvalidaError,
)

class Biblioteca:
    def __init__(self):
        self.catalogo: Dict[str, Libro] = {}
        self.usuarios: Dict[str, Usuario] = {}
        self.prestamos: Dict[str, Prestamo] = {}

    # CRUD Libros
    def agregar_libro(self, libro: Libro) -> None:
        self.catalogo[libro.isbn] = libro

    def obtener_libro(self, isbn: str) -> Libro:
        if isbn not in self.catalogo:
            raise LibroNoExisteError(f"No existe ISBN: {isbn}")
        return self.catalogo[isbn]

    def eliminar_libro(self, isbn: str) -> None:
        if isbn not in self.catalogo:
            raise LibroNoExisteError(f"No existe ISBN: {isbn}")
        del self.catalogo[isbn]

    # CRUD Usuarios
    def agregar_usuario(self, usuario: Usuario) -> None:
        self.usuarios[usuario.id] = usuario

    def obtener_usuario(self, user_id: str) -> Usuario:
        if user_id not in self.usuarios:
            raise UsuarioNoExisteError(f"No existe usuario: {user_id}")
        return self.usuarios[user_id]

    # Búsquedas
    def buscar_por_titulo(self, texto: str) -> List[Libro]:
        t = texto.lower().strip()
        return [l for l in self.catalogo.values() if t in l.titulo.lower()]

    def buscar_por_autor(self, texto: str) -> List[Libro]:
        t = texto.lower().strip()
        return [l for l in self.catalogo.values() if t in l.autor.lower()]

    # Préstamos
    def prestar(self, prestamo_id: str, isbn: str, user_id: str, fecha: date | None = None) -> Prestamo:
        if prestamo_id in self.prestamos:
            raise PrestamoDuplicadoError(f"Ya existe préstamo con id {prestamo_id}")

        libro = self.obtener_libro(isbn)
        if not libro.disponible:
            raise LibroNoDisponibleError(f"Libro {isbn} no disponible")

        usuario = self.obtener_usuario(user_id)
        self.catalogo[isbn] = libro.con_disponibilidad(False)
        usuario.libros_prestados.append(isbn)

        p = Prestamo(
            id=prestamo_id,
            libro_isbn=isbn,
            usuario_id=user_id,
            fecha_prestamo=fecha or date.today(),
        )
        self.prestamos[prestamo_id] = p
        return p

    def devolver(self, prestamo_id: str, fecha: date | None = None) -> Prestamo:
        if prestamo_id not in self.prestamos:
            raise DevolucionInvalidaError(f"No existe préstamo {prestamo_id}")
        p = self.prestamos[prestamo_id]
        if p.fecha_devolucion is not None:
            raise DevolucionInvalidaError("El préstamo ya fue devuelto")

        p.devolver(fecha)

        libro = self.obtener_libro(p.libro_isbn)
        self.catalogo[p.libro_isbn] = libro.con_disponibilidad(True)

        usuario = self.obtener_usuario(p.usuario_id)
        if p.libro_isbn in usuario.libros_prestados:
            usuario.libros_prestados.remove(p.libro_isbn)

        return p

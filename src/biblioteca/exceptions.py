class LibroNoDisponibleError(Exception):
    """Se lanza cuando un libro no está disponible para préstamo."""
    pass


class UsuarioNoExisteError(Exception):
    """Se lanza cuando se intenta acceder a un usuario inexistente."""
    pass


class LibroNoExisteError(Exception):
    """Se lanza cuando se intenta acceder a un libro inexistente."""
    pass


class PrestamoDuplicadoError(Exception):
    """Se lanza cuando ya existe un préstamo con el mismo ID."""
    pass


class DevolucionInvalidaError(Exception):
    """Se lanza cuando se intenta devolver un libro que no tiene préstamo válido."""
    pass

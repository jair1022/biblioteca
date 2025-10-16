from dataclasses import dataclass
from datetime import date

@dataclass
class Prestamo:
    id: str
    libro_isbn: str
    usuario_id: str
    fecha_prestamo: date
    fecha_devolucion: date | None = None

    def devolver(self, fecha: date | None = None):
        """Marca el préstamo como devuelto."""
        if self.fecha_devolucion is not None:
            raise ValueError("El préstamo ya fue devuelto.")
        self.fecha_devolucion = fecha or date.today()

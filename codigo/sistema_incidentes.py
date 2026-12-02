"""Base demostrativa: Clase 13. Usa solo datos ficticios."""
from dataclasses import dataclass
from pathlib import Path
import csv

NIVELES = ("Critica", "Alta", "Media", "Baja")

@dataclass
class Incidente:
    folio: str
    gravedad: str
    estado: str = "Abierto"
    tipo: str = "General"

    def __post_init__(self):
        if not self.folio or not self.folio.strip():
            raise ValueError("Folio requerido")
        if self.gravedad not in NIVELES:
            raise ValueError("Gravedad no permitida")
        if self.estado not in ("Abierto", "Cerrado"):
            raise ValueError("Estado no permitido")

class GestorIncidentes:
    def __init__(self):
        self._incidentes: list[Incidente] = []

    def agregar(self, incidente: Incidente) -> None:
        """Registra un incidente y evita que existan folios duplicados."""
        if any(i.folio == incidente.folio for i in self._incidentes):
            raise ValueError("Folio duplicado")
        self._incidentes.append(incidente)

    def listar(self) -> list[Incidente]:
        """Devuelve una copia de la lista de incidentes registrados."""
        return list(self._incidentes)

    def pendientes_priorizados(self) -> list[Incidente]:
        """Lista los abiertos por gravedad sin cambiar el origen, con orden estable."""
        pos = {n: i for i, n in enumerate(NIVELES)}
        return sorted(
            (x for x in self._incidentes if x.estado == "Abierto"),
            key=lambda x: pos[x.gravedad],
        )

class ExportadorCSV:
    CAMPOS = ("folio", "tipo", "gravedad", "estado")

    def exportar(self, incidentes: list[Incidente], destino: Path) -> Path:
        """Exporta un CSV con encabezado, incluso para entrada vacía."""
        destino = Path(destino)
        with destino.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.CAMPOS)
            writer.writeheader()
            for x in incidentes:
                writer.writerow({"folio": x.folio, "tipo": x.tipo,
                                 "gravedad": x.gravedad, "estado": x.estado})
        return destino

def crear_datos_demo():
    gestor = GestorIncidentes()
    for item in [
        ("INC-201", "Media", "Abierto", "General"),
        ("INC-202", "Critica", "Abierto", "Malware"),
        ("INC-203", "Alta", "Cerrado", "Acceso"),
        ("INC-204", "Alta", "Abierto", "Acceso"),
        ("INC-205", "Alta", "Abierto", "Malware"),
    ]:
        gestor.agregar(Incidente(*item))
    return gestor

if __name__ == "__main__":
    g = crear_datos_demo()
    print("Pendientes:", [x.folio for x in g.pendientes_priorizados()])

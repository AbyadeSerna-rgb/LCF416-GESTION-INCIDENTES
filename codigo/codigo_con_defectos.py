"""LABORATORIO CONTROLADO: contiene dos errores intencionales. NO usar en producción."""
from sistema_incidentes import Incidente, NIVELES


class GestorConDefectos:
    def __init__(self):
        self._incidentes = []

    def agregar(self, incidente: Incidente):
        self._incidentes.append(incidente)

    def listar(self):
        return list(self._incidentes)

    def pendientes_priorizados(self):
        pos = {nivel: i for i, nivel in enumerate(NIVELES)}
        # ATENCION: hay dos fallos de lógica que deben detectarse por tests.
        self._incidentes.sort(key=lambda x: pos[x.gravedad])
        return list(self._incidentes)


if __name__ == "__main__":
    g = GestorConDefectos()
    g.agregar(Incidente("A", "Baja", "Abierto"))
    g.agregar(Incidente("B", "Critica", "Cerrado"))
    print("Antes de consultar, la lista es:", [x.folio for x in g.listar()])
    print("Reporte:", [x.folio for x in g.pendientes_priorizados()])
    print("Después de consultar:", [x.folio for x in g.listar()])
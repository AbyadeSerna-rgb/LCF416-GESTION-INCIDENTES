import csv
from pathlib import Path

class ExportadorCSV:
    CAMPOS = ("folio", "tipo", "gravedad", "estado")

    def construir_filas(self, incidentes):
        filas = []

        for incidente in incidentes:
            filas.append({
                "folio": incidente.folio,
                "tipo": incidente.tipo,
                "gravedad": incidente.gravedad,
                "estado": incidente.estado
            })

        return filas

    def exportar(self, incidentes, destino):
        destino = Path(destino)

        filas = self.construir_filas(incidentes)

        with destino.open(
            "w",
            encoding="utf-8-sig",
            newline=""
        ) as archivo:

            escritor = csv.DictWriter(
                archivo,
                fieldnames=self.CAMPOS
            )

            escritor.writeheader()
            escritor.writerows(filas)

        print(f"Archivo CSV generado: {destino}")
        return destino
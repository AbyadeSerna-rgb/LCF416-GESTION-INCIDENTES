import unittest
import csv
import tempfile
from pathlib import Path

from sistema_incidentes import Incidente, GestorIncidentes, ExportadorCSV

class TestIncidentes(unittest.TestCase):
    def test_gravedad_invalida(self):
        with self.assertRaises(ValueError):
            Incidente("INC-001", "Urgente")

    def test_folio_duplicado(self):
        gestor = GestorIncidentes()
        gestor.agregar(Incidente("INC-001", "Alta"))
        with self.assertRaises(ValueError):
            gestor.agregar(Incidente("INC-001", "Baja"))
    
    def test_prioridad_estable(self):
        #ARRANGE: preparar los incidentes y el gestor
        gestor = GestorIncidentes()

        incidente1 = Incidente("INC-003", "Alta")
        incidente2 = Incidente("INC-001", "Critica")
        incidente3 = Incidente("INC-002", "Alta")

        gestor.agregar(incidente1)
        gestor.agregar(incidente2)
        gestor.agregar(incidente3)

        #ACT: consultar los incidentes priorizados
        resultado = gestor.pendientes_priorizados()

        #ASSERT: verificar el orden y conservar los folios
        folios_esperados = ["INC-001", "INC-003", "INC-002"]
        folios_obtenidos = [i.folio for i in resultado]

        self.assertEqual(folios_obtenidos, folios_esperados)
    
    def test_filtrado_cerrado_intercalado(self):
        #ARRANGE: crear abiertos y un cerrado entre ellos
        gestor = GestorIncidentes()

        gestor.agregar(Incidente("INC-004", "Alta", "Abierto"))
        gestor.agregar(Incidente("INC-005", "Critica", "Cerrado"))
        gestor.agregar(Incidente("INC-006", "Media", "Abierto"))

        #ACT: obtener los pendientes priorizados
        resultado = gestor.pendientes_priorizados()

        #ASSERT: el cerrado no debe aparecer
        folios = [i.folio for i in resultado]

        self.assertNotIn("INC-005", folios)
        self.assertEqual(set(folios), {"INC-004", "INC-006"})

    def test_sin_incidentes_abiertos(self):
        #ARRANGE: registrar únicamente incidentes cerrados
        gestor = GestorIncidentes()

        gestor.agregar(Incidente("INC-007", "Alta", "Cerrado"))
        gestor.agregar(Incidente("INC-008", "Critica", "Cerrado"))

        #ACT: consultar los pendientes priorizados
        resultado = gestor.pendientes_priorizados()

        #ASSERT: no debe haber pendientes
        self.assertEqual(resultado, [])
    
    def test_no_mutacion_lista_original(self):
        #ARRANGE: registrar incidentes en un orden específico
        gestor = GestorIncidentes()

        gestor.agregar(Incidente("INC-009", "Baja"))
        gestor.agregar(Incidente("INC-010", "Critica"))
        gestor.agregar(Incidente("INC-011", "Alta"))

        antes = [i.folio for i in gestor.listar()]

        #ACT: consultar los incidentes priorizados
        gestor.pendientes_priorizados()

        despues = [i.folio for i in gestor.listar()]

        #ASSERT: el orden original debe conservarse
        self.assertEqual(antes, despues)

    def test_listar_devuelve_lista_nueva(self):
        #ARRANGE: crear un gestor con un incidente
        gestor = GestorIncidentes()
        gestor.agregar(Incidente("INC-012", "Alta"))

        #ACT: obtener una lista y modificarla
        copia = gestor.listar()
        copia.clear()

        #ASSERT: la lista interna debe conservar el incidente
        self.assertEqual(len(gestor.listar()), 1)
    
    def test_csv_datos(self):
        #ARRANGE: preparar dos incidentes
        incidentes = [
            Incidente("INC-013", "Critica", "Abierto", "Malware"),
            Incidente("INC-014", "Alta", "Cerrado", "Acceso")
        ]

        exportador = ExportadorCSV()

        #ACT: crear un archivo CSV temporal y exportar
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "reporte.csv"
            exportador.exportar(incidentes, ruta)

            #Leer el CSV utilizando DictReader
            with ruta.open("r", encoding="utf-8-sig", newline="") as archivo:
                lector = csv.DictReader(archivo)
                filas = list(lector)

                #ASSERT: comprobar encabezados
                self.assertEqual(
                    lector.fieldnames,
                    ["folio", "tipo", "gravedad", "estado"]
                )

                #ASSERT: comprobar contenido
                self.assertEqual(len(filas), 2)

                self.assertEqual(filas[0]["folio"], "INC-013")
                self.assertEqual(filas[0]["tipo"], "Malware")
                self.assertEqual(filas[0]["gravedad"], "Critica")
                self.assertEqual(filas[0]["estado"], "Abierto")

                self.assertEqual(filas[1]["folio"], "INC-014")
                self.assertEqual(filas[1]["tipo"], "Acceso")
                self.assertEqual(filas[1]["gravedad"], "Alta")
                self.assertEqual(filas[1]["estado"], "Cerrado")
    
    def test_csv_vacio(self):
        #ARRANGE: preparar una lista vacía
        incidentes = []
        exportador = ExportadorCSV()

        #ACT: exportar a un archivo temporal
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "reporte_vacio.csv"
            exportador.exportar(incidentes, ruta)

            #ASSERT: comprobar que el archivo existe
            self.assertTrue(ruta.exists())

            #Leer el archivo CSV
            with ruta.open("r", encoding="utf-8-sig", newline="") as archivo:
                lector = csv.DictReader(archivo)
                filas = list(lector)

                #Comprobar que conserva exactamente los encabezados
                self.assertEqual(
                    lector.fieldnames,
                    ["folio", "tipo", "gravedad", "estado"]
                )

                #Comprobar que no contiene filas de datos
                self.assertEqual(len(filas), 0)


if __name__ == "__main__":
    unittest.main()

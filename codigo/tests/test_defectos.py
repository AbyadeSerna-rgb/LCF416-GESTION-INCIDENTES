import unittest

from sistema_incidentes import Incidente
from codigo_con_defectos_corregido import GestorConDefectos

class TestDefectos(unittest.TestCase):

    def test_no_incluir_cerrados(self):
        #ARRANGE
        gestor = GestorConDefectos()
        gestor.agregar(Incidente("INC-020", "Alta", "Abierto"))
        gestor.agregar(Incidente("INC-021", "Critica", "Cerrado"))

        #ACT
        resultado = gestor.pendientes_priorizados()
        folios = [i.folio for i in resultado]

        #ASSERT
        self.assertNotIn("INC-021", folios)

    def test_no_modificar_lista_original(self):
        #ARRANGE
        gestor = GestorConDefectos()
        gestor.agregar(Incidente("INC-022", "Baja", "Abierto"))
        gestor.agregar(Incidente("INC-023", "Critica", "Abierto"))

        antes = [i.folio for i in gestor.listar()]

        #ACT
        gestor.pendientes_priorizados()
        despues = [i.folio for i in gestor.listar()]

        #ASSERT
        self.assertEqual(antes, despues)

if __name__ == "__main__":
    unittest.main()
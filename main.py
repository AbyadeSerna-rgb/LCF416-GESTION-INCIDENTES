from exportador_csv import ExportadorCSV

#1 CLASE USUARIO
class Usuario:
    def __init__(self, id_usuario, nombre):
        self.id = id_usuario
        self.nombre = nombre

    def resumen(self):
        return f"Usuario {self.id}: {self.nombre}"

#2 CLASE PADRE INCIDENTE
class Incidente:
    tipo = "General"
    GRAVEDADES_VALIDAS = ("Critica", "Alta", "Media", "Baja")

    def __init__(self, folio, descripcion, gravedad):
        #Validar el folio
        if isinstance(folio, int):
            self.folio = f"INC-{folio:03d}"
        elif isinstance(folio, str) and folio.strip():
            self.folio = folio.strip()
        else:
            raise ValueError("El folio es obligatorio")

        self.id = folio

        #Validar la descripción
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("La descripción es obligatoria")

        self.descripcion = descripcion.strip()

        #La gravedad se valida mediante la propiedad
        self.gravedad = gravedad

        #El estado inicial siempre es Abierto
        self._estado = "Abierto"

        #Asociación con Usuario
        self.responsable = None

    @property
    def gravedad(self):
        return self._gravedad

    @gravedad.setter
    def gravedad(self, valor):
        if valor not in self.GRAVEDADES_VALIDAS:
            raise ValueError("Gravedad no permitida")

        self._gravedad = valor

    @property
    def estado(self):
        return self._estado

    def cerrar(self):
        self._estado = "Cerrado"
        print(f"Incidente {self.folio} cerrado.")

    def reabrir(self):
        self._estado = "Abierto"
        print(f"Incidente {self.folio} reabierto.")

    def asignar_responsable(self, usuario):
        if not isinstance(usuario, Usuario):
            print("Error: el responsable debe ser un Usuario.")
            return

        self.responsable = usuario
        print(f"Responsable asignado al incidente {self.folio}.")

    def generar_reporte(self):
        responsable = (
            self.responsable.nombre
            if self.responsable
            else "Sin responsable"
        )

        return (
            f"Folio: {self.folio}\n"
            f"Descripción: {self.descripcion}\n"
            f"Gravedad: {self.gravedad}\n"
            f"Estado: {self.estado}\n"
            f"Responsable: {responsable}"
        )

    def resumen(self):
        return self.generar_reporte()

#3 CLASE HIJA: INCIDENTE MALWARE
class IncidenteMalware(Incidente):
    tipo = "Malware"

    def __init__(self, folio, descripcion, gravedad, familia):
        super().__init__(folio, descripcion, gravedad)
        self.familia = familia

    def generar_reporte(self):
        reporte = super().generar_reporte()
        return (
            f"{reporte}\n"
            f"Tipo: {self.tipo}\n"
            f"Familia de malware: {self.familia}"
        )

#4 CLASE HIJA: INCIDENTE ACCESO
class IncidenteAcceso(Incidente):
    tipo = "Acceso"

    def __init__(
        self,
        folio,
        descripcion,
        gravedad,
        usuario_afectado,
        intentos_detectados
    ):
        super().__init__(folio, descripcion, gravedad)
        self.usuario_afectado = usuario_afectado
        self.intentos_detectados = intentos_detectados

    def generar_reporte(self):
        reporte = super().generar_reporte()
        return (
            f"{reporte}\n"
            f"Tipo: {self.tipo}\n"
            f"Usuario afectado: {self.usuario_afectado}\n"
            f"Intentos detectados: {self.intentos_detectados}"
        )

#5 CLASE NOTIFICADOR
class Notificador:
    def enviar(self, incidente):
        print("\n--- NOTIFICACIÓN ---")
        print(f"Incidente: {incidente.folio}")
        print(f"Descripción: {incidente.descripcion}")

        if incidente.responsable is not None:
            print(f"Responsable: {incidente.responsable.nombre}")
        else:
            print("Responsable: Sin asignar")

        print(f"Estado: {incidente.estado}")
        print("Notificación de cierre enviada.")
        print("--------------------")

#6 CLASE GESTOR DE INCIDENTES
class GestorIncidentes:
    ORDEN_GRAVEDAD = {
        "Critica": 0,
        "Alta": 1,
        "Media": 2,
        "Baja": 3
    }

    def __init__(self):
        self.incidentes = []

    def registrar_incidente(self, incidente):
        if not isinstance(incidente, Incidente):
            print("Error: se debe registrar un objeto Incidente.")
            return False

        #Evitar folios duplicados
        for registrado in self.incidentes:
            if registrado.folio == incidente.folio:
                print(f"Error: el folio {incidente.folio} ya existe.")
                return False

        self.incidentes.append(incidente)
        print(f"Incidente {incidente.folio} registrado correctamente.")
        return True

    def listar(self):
        """Devuelve una copia de los incidentes registrados."""
        return list(self.incidentes)

    def quitar_incidente(self, folio):
        for incidente in self.incidentes:
            if incidente.folio == folio or incidente.id == folio:
                self.incidentes.remove(incidente)
                print(f"Incidente {incidente.folio} eliminado.")
                return incidente

        print("No se encontró el incidente.")
        return None

    def contar_por_gravedad(self):
        conteo = {
            gravedad: 0
            for gravedad in self.ORDEN_GRAVEDAD
        }

        for incidente in self.incidentes:
            conteo[incidente.gravedad] += 1

        return conteo

    def asignar_responsable(self, incidente, usuario):
        if incidente not in self.incidentes:
            print("Error: el incidente no está registrado.")
            return

        incidente.asignar_responsable(usuario)

    def consultar_incidentes(self):
        if not self.incidentes:
            print("No hay incidentes registrados.")
            return

        for incidente in self.incidentes:
            print(incidente.generar_reporte())
            print("-" * 40)

        print(f"Total de incidentes: {len(self.incidentes)}")

    def pendientes_priorizados(self):
        """Devuelve incidentes abiertos ordenados por gravedad."""
        pendientes = [
            incidente
            for incidente in self.incidentes
            if incidente.estado == "Abierto"
        ]

        return sorted(
            pendientes,
            key=lambda incidente: self.ORDEN_GRAVEDAD[
                incidente.gravedad
            ]
        )

    def pendientes_por_gravedad(self, gravedad):
        """Consulta pendientes de una gravedad específica."""
        if gravedad not in self.ORDEN_GRAVEDAD:
            raise ValueError("Gravedad no permitida")

        return [
            incidente
            for incidente in self.pendientes_priorizados()
            if incidente.gravedad == gravedad
        ]

    def cerrar_incidente(self, incidente, notificador):
        if incidente not in self.incidentes:
            print("Error: el incidente no está registrado.")
            return False

        if not isinstance(notificador, Notificador):
            print("Error: se requiere un objeto Notificador.")
            return False

        incidente.cerrar()
        notificador.enviar(incidente)
        return True

#7: CLASE MENÚ DE CONSOLA
class MenuConsola:
    def __init__(self, gestor, exportador):
        self.gestor = gestor
        self.exportador = exportador
        self.notificador = Notificador()

    def mostrar_menu(self):
        print("\n===== SISTEMA DE GESTION DE INCIDENTES =====")
        print("1. Registrar incidente")
        print("2. Consultar todos los incidentes")
        print("3. Cerrar o reabrir incidente")
        print("4. Consultar pendientes por gravedad")
        print("5. Exportar pendientes a CSV")
        print("6. Salir")

    def registrar_incidente(self):
        print("\n===== REGISTRO DE INCIDENTE =====")

        folio = input("Folio: ").strip()
        descripcion = input("Descripcion: ").strip()
        gravedad = input(
            "Gravedad (Critica, Alta, Media, Baja): "
        ).strip()

        print("\nTipo de incidente:")
        print("1. General")
        print("2. Malware")
        print("3. Acceso")

        tipo = input("Selecciona el tipo: ").strip()

        try:
            if tipo == "1":
                incidente = Incidente(
                    folio, descripcion, gravedad
                )
            elif tipo == "2":
                familia = input("Familia de malware: ").strip()

                incidente = IncidenteMalware(
                    folio, descripcion, gravedad, familia
                )
            elif tipo == "3":
                usuario = input("Usuario afectado: ").strip()
                intentos = int(
                    input("Intentos detectados: ")
                )

                incidente = IncidenteAcceso(
                    folio, descripcion, gravedad,
                    usuario, intentos
                )
            else:
                print("Tipo de incidente no valido.")
                return

            self.gestor.registrar_incidente(incidente)
        except ValueError as error:
            print(f"Error de registro: {error}")

    def consultar_incidentes(self):
        print("\n===== INCIDENTES REGISTRADOS =====")
        self.gestor.consultar_incidentes()

    def cambiar_estado(self):
        folio = input("Ingresa el folio del incidente: ").strip()

        incidente = next(
            (
                item for item in self.gestor.listar()
                if item.folio == folio
            ),
            None
        )

        if incidente is None:
            print("No se encontro el incidente.")
            return

        print("\n1. Cerrar incidente")
        print("2. Reabrir incidente")

        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            self.gestor.cerrar_incidente(
                incidente, self.notificador
            )
        elif opcion == "2":
            incidente.reabrir()
        else:
            print("Opcion no valida.")

    def consultar_pendientes(self):
        gravedad = input(
            "Gravedad a consultar (Critica, Alta, Media, Baja): "
        ).strip()

        try:
            pendientes = self.gestor.pendientes_por_gravedad(
                gravedad
            )

            print(f"\n===== PENDIENTES: {gravedad} =====")

            if not pendientes:
                print("No hay pendientes con esa gravedad.")
                return

            for incidente in pendientes:
                print(incidente.generar_reporte())
                print("-" * 40)

        except ValueError as error:
            print(f"Error: {error}")

    def exportar_pendientes(self):
        pendientes = self.gestor.pendientes_priorizados()

        self.exportador.exportar(
            pendientes,
            "incidentes_pendientes.csv"
        )

    def ejecutar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Selecciona una opcion: ").strip()

            if opcion == "1":
                self.registrar_incidente()
            elif opcion == "2":
                self.consultar_incidentes()
            elif opcion == "3":
                self.cambiar_estado()
            elif opcion == "4":
                self.consultar_pendientes()
            elif opcion == "5":
                self.exportar_pendientes()
            elif opcion == "6":
                print("Gracias por utilizar el sistema.")
                break
            else:
                print("Opcion no valida. Intenta nuevamente.")

#PROGRAMA PRINCIPAL

if __name__ == "__main__":
    gestor = GestorIncidentes()
    exportador = ExportadorCSV()

    menu = MenuConsola(gestor, exportador)

    menu.ejecutar()
# Sistema de Gestión de Incidentes de Ciberseguridad

## Proyecto integrador final
**Programación Orientada a Objetos — Universidad Villasunción**

## Descripción

Aplicación de consola desarrollada en Python para registrar, consultar, priorizar y administrar incidentes de ciberseguridad.

El sistema utiliza programación orientada a objetos mediante clases, herencia, encapsulamiento, polimorfismo, asociación y gestión de colecciones.

## Funcionalidades

- Registrar incidentes con folio, descripción, gravedad y estado.
- Validar que los folios sean obligatorios y no estén duplicados.
- Gestionar incidentes generales, de malware y de acceso.
- Generar reportes especializados mediante polimorfismo.
- Cerrar y reabrir incidentes.
- Consultar incidentes por gravedad.
- Priorizar incidentes abiertos respetando el orden de registro cuando tienen la misma gravedad.
- Exportar incidentes pendientes a un archivo CSV.
- Administrar las operaciones mediante un menú interactivo de consola.

## Requisitos

- Python 3.
- No requiere instalación de bibliotecas externas.

## Ejecución

Desde la carpeta raíz del proyecto, ejecutar:

```bash
py main.py
```

El programa mostrará un menú con las opciones disponibles para administrar los incidentes.

## Ejecución de pruebas automatizadas

Para ejecutar las pruebas desde la carpeta raíz:

```bash
py -m unittest discover -s . -p "test_*.py" -v
```

Las pruebas verifican reportes especializados, polimorfismo, validación de gravedad y folios, manejo de estados, priorización, filtrado, estabilidad del orden y exportación CSV.

## Exportación CSV

El sistema permite exportar los incidentes pendientes a un archivo CSV con los siguientes campos:

- folio
- tipo
- gravedad
- estado

El archivo generado se denomina `incidentes_pendientes.csv`. Si no existen incidentes pendientes, se genera el archivo con sus encabezados.

## Estructura principal

- `main.py`: clases del sistema, gestor de incidentes y menú de consola.
- `exportador_csv.py`: construcción y exportación de archivos CSV.
- `test_incidentes.py`: pruebas automatizadas de clases, validaciones y estados.
- `test_priorizacion.py`: pruebas de priorización y orden estable.
- `test_exportador_csv.py`: pruebas del exportador y validación de resultados.
- `codigo/`: código y documentación histórica de actividades del curso.
- `docs/`: documentos de actividades y documentación complementaria.

## Datos y seguridad

El proyecto utiliza datos ficticios para fines académicos. No requiere conexión a internet ni almacenamiento en bases de datos.

## Autoría

Proyecto académico elaborado como parte de la asignatura Programación Orientada a Objetos.
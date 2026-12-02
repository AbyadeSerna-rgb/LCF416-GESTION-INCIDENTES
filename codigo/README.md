# Sistema de Gestión de Incidentes

## 1. Objetivo

Este proyecto tiene como objetivo desarrollar y probar un sistema básico para gestionar incidentes de ciberseguridad mediante Python.

Permite registrar incidentes, validar sus datos, consultar los incidentes pendientes por nivel de gravedad y exportar reportes en formato CSV.

El proyecto también incluye pruebas automatizadas para verificar su funcionamiento y detectar errores.

## 2. Requisitos

- Python 3.9 o superior.
- Visual Studio Code (opcional).
- No requiere instalar librerías externas, ya que utiliza módulos de la biblioteca estándar de Python.

## 3. Estructura del proyecto

codigo/
│
├── sistema_incidentes.py
├── codigo_con_defectos.py
├── codigo_con_defectos_corregido.py
├── diff_antes_despues.txt
├── README.md
├── CHANGELOG.md
│
└── tests/
    ├── __init__.py
    ├── test_incidentes.py
    └── test_defectos.py

## 4. Funcionalidades principales

- Registro de incidentes.
- Validación de folios y niveles de gravedad.
- Prevención de folios duplicados.
- Filtrado de incidentes abiertos.
- Priorización por gravedad.
- Conservación del orden original de los registros.
- Exportación de reportes CSV.
- Pruebas automatizadas con `unittest`.

## 5. Instrucciones de ejecución

Abrir una terminal dentro de la carpeta `codigo`.

Para ejecutar el sistema principal:

py sistema_incidentes.py

Para ejecutar el programa con defectos:

py codigo_con_defectos.py

Para ejecutar la copia corregida:

py codigo_con_defectos_corregido.py

## 6. Ejecución de pruebas

Para ejecutar todas las pruebas automatizadas:

py -m unittest discover -s tests -p "test_*.py" -v

Para ejecutar únicamente las pruebas del sistema:

py -m unittest discover -s tests -p "test_incidentes.py" -v

Para ejecutar las pruebas de defectos y sus reparaciones:

py -m unittest discover -s tests -p "test_defectos.py" -v

Las pruebas utilizan `unittest` y verifican las validaciones, el filtrado, la priorización, la conservación de datos y la exportación CSV.

## 7. Datos ficticios

El sistema utiliza información de ejemplo creada exclusivamente para fines académicos.

Ejemplos de folios:

- INC-201
- INC-202
- INC-203
- INC-204
- INC-205

Los tipos de incidentes utilizados incluyen Malware, Acceso y General. Los niveles de gravedad son Crítica, Alta, Media y Baja.

No se utilizan datos personales ni información real de organizaciones.

## 8. Consideraciones

Este proyecto es una simulación educativa. Su propósito es practicar programación orientada a objetos, pruebas automatizadas, depuración y documentación de software.
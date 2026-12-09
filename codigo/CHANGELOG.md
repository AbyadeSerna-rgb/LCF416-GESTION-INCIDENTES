# CHANGELOG

Registro de cambios del Sistema de Gestión de Incidentes de Ciberseguridad.

## Versión 1.0 – 08/12/2026

### Agregado
- Registro de incidentes mediante folio, descripción y gravedad.
- Validación de folios obligatorios y detección de folios duplicados.
- Gestión de incidentes generales, de malware y de acceso.
- Reportes especializados mediante sobrescritura de métodos.
- Menú interactivo de consola.
- Operaciones para cerrar y reabrir incidentes.
- Consulta de incidentes por gravedad.
- Priorización de incidentes abiertos con orden estable.
- Exportación de incidentes pendientes a CSV.
- Prueba automatizada para validar folios vacíos.
- README principal con descripción, funcionalidades e instrucciones de ejecución.

### Corregido
- Exclusión de incidentes cerrados en la consulta de pendientes.
- Conservación de la lista original durante la priorización.
- Rechazo de registros con folios duplicados.
- Validación de gravedades no permitidas.

### Pruebas
- Se ejecutaron 18 pruebas automatizadas.
- Todas las pruebas finalizaron correctamente.
- Se verificaron reportes, polimorfismo, estados, validaciones, priorización, filtrado y exportación CSV.

### Documentación
- Se conserva la documentación histórica de las actividades del curso.
- Se incorpora documentación general del proyecto final.
# Guía de cambios · ¿El tipo de boleta importa?

Distinguí porcentajes de índices, preservá los decimales y las fuentes. Mantené las dos versiones lingüísticas y el CSV alineados. Evitá atribuir causalidad a una comparación descriptiva.

## Antes de editar

Consultá [la arquitectura](ARCHITECTURE.md) y [los cambios recientes](CHANGELOG.md). Identificá la rama y la versión de los archivos disponibles. Si hay trabajo simultáneo, compará los cambios antes de integrar. Conservá el diseño y las rutas públicas salvo que la tarea requiera modificarlos.

## Prueba de regresión

Cruzá provincia y año para cada uno de los siete indicadores en ambos idiomas. Verificá la descarga y la visualización de las series de referencia por separado. Probá la tarea con teclado y en una pantalla angosta.

## Entrega

Indicá qué archivos cambiaron, qué probaste y qué falta validar. Para cambios de comportamiento, actualizá el historial. Si cambia el flujo de datos, actualizá también la arquitectura.

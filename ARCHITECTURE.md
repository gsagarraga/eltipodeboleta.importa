# Arquitectura · ¿El tipo de boleta importa?

## Entrada y datos

index.html e index-en.html contienen copias de las series en DATA. Chart.js grafica esos valores. El CSV es una descarga independiente.

## Componentes y dependencias

presentar.html, control.html y control.js corresponden a la presentación. BALLOT_IMAGES referencia archivos compartidos en boletas/.

## Verificación de extremo a extremo

Cruzá provincia y año para cada uno de los siete indicadores en ambos idiomas. Verificá la descarga y la visualización de las series de referencia por separado.


## Pruebas de la actualización

Para publicar, incluí lib/ con su licencia y boletas/ junto a los HTML. En ambas versiones, bloqueá las conexiones externas y verificá los gráficos y las cuatro boletas. Si falta la biblioteca se ofrece el CSV.

Desde la raíz, ejecutá `python tests/verificar.py` con Python 3. El control usa la biblioteca estándar y lee los archivos locales.

[Volver al proyecto](README.md)

## Navegación móvil

El bloque de navegación al final del HTML usa pushState y popstate para cerrar una capa por vez mediante sus controles. Al cambiar esos controles, revisar los selectores de layers y probar el cierre manual y con Atrás.

## Control de publicación

Ejecutá `python3 tests/sitio.py` antes de integrar cambios. Verifica metadatos, dependencias locales, sintaxis JavaScript y los controles de datos disponibles. Si cambia la interfaz, revisá el teclado y el ancho móvil.

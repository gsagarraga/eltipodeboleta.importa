# ¿El tipo de boleta importa?

[Abrir el proyecto](https://gsagarraga.github.io/eltipodeboleta.importa/) · [Más proyectos de Gonzalo Sagarraga](https://gsagarraga.github.io/)

Visualización bilingüe del trabajo final de Gonzalo Sagarraga sobre 24 elecciones provinciales de Córdoba, Entre Ríos, Neuquén y Santa Fe entre 2003 y 2023.

Explorá los indicadores, cambiá de idioma y descargá [la base](tfg-boletas-datos.csv). El [diccionario de variables](datos-README.md) incluye fuentes, licencia de los datos y cita.

## Vista local

Desde la raíz del repositorio, ejecutá `python -m http.server 8000 --bind 127.0.0.1` con Python 3 y abrí [la portada](http://127.0.0.1:8000/). En Windows también podés usar `py` en lugar de `python`. Algunos recursos externos pueden requerir conexión.

## Mantenimiento

- [Arquitectura y recorrido de los datos](ARCHITECTURE.md)
- [Guía de cambios y pruebas](AGENTS.md)
- [Contexto para Claude](CLAUDE.md)
- [Historial](CHANGELOG.md) y [tareas propuestas](TODO.md)


## Portada del estudio

[![Vista de ¿El tipo de boleta importa?](og-image.jpg)](https://gsagarraga.github.io/eltipodeboleta.importa/)

## Verificación local

Ejecutá `python3 tests/sitio.py` desde la raíz antes de publicar. Requiere Python 3 y Node.js.

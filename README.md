# 🐍 2026-01 Python Basics

¡Bienvenido al repositorio **2026-01 Python Basics**! 🚀

Este proyecto es un espacio de estudio personal dedicado al aprendizaje progresivo del lenguaje de programación Python. Está diseñado para avanzar desde los conceptos más básicos para un principiante, hasta alcanzar la preparación necesaria para aprobar la certificación **PCEP (Certified Entry-Level Python Programmer — examen `PCEP-30-02`)** del Python Institute.

---

## 📂 Estructura del Repositorio

El repositorio está organizado en dos secciones principales, pensadas para separar la práctica progresiva por sprints de la ruta semanal enfocada en la certificación:

### 1. 📘 `2026-01-Fundamentos-De-Python`

Estructurada bajo una metodología de aprendizaje práctico que abarca **7 Sprints** y **14 semanas de práctica**, organizada en tres fases más un proyecto integrador final:

- **`01.Learn/` (Aprender):** Ejemplos guiados y laboratorios en código (`Sprint1` a `Sprint6` y `sprint7`) para comprender cada concepto, detectar errores comunes y explorar casos límite.
- **`02.Doing/` (Hacer):** Ejercicios de seguimiento y entregables organizados de `Sprint1` a `Sprint7`, que incluyen la serie de **70 Drills semanales** (`Drills_Semana_1` a `Drills_Semana_14`).
- **`03.Practice/` (Practicar):** Retos independientes y proyectos cortos para consolidar lo aprendido (scripts iniciales en la raíz de la carpeta y subcarpetas `sprint4/`, `sprint5/`, `Sprint6/` y `sprint7/`). En `sprint7/` se incluyen recursos específicos de preparación para el examen (`bitacora_pcep_personal.py`, `preguntas_PCEP.py`, `trampas_colecciones.py` y `gran_repaso.py`).
- **`Project/` (Proyecto Capstone):** Proyecto integrador final en `proyecto_capstone.py` (*Sistema de Gestión de Inventario*), que reúne validación de entradas, manejo de excepciones (`try/except`), CRUD completo sobre listas y diccionarios, búsquedas, alertas de stock bajo y reportes tabulares en consola.

#### Mapa de Temas por Sprint

| Sprint | Semanas | Temas principales |
| :--- | :---: | :--- |
| **Sprint 1** | 1 – 2 | Variables, `print()`, `input()`, conversión de tipos (*casting*) |
| **Sprint 2** | 3 – 4 | Operadores, booleanos y condicionales (`if` / `elif` / `else`) |
| **Sprint 3** | 5 – 6 | Bucles (`for`, `while`) y control de flujo |
| **Sprint 4** | 7 – 8 | Colecciones secuenciales: listas y tuplas |
| **Sprint 5** | 9 – 10 | Diccionarios y manipulación avanzada de cadenas (`str`) |
| **Sprint 6** | 11 – 12 | Funciones, alcance (*scope*), modularización y manejo de errores |
| **Sprint 7** | 13 – 14 | Repaso integrador PCEP, trampas de alcance/colecciones, excepciones y Proyecto Capstone |

### 2. 🎓 `Python-PCEP`

Ruta de estudio intensiva enfocada en el temario oficial del examen **`PCEP-30-02`**, organizada cronológicamente:

- **`semana-1/` a `semana-13/`:** Ejercicios progresivos, casos prácticos, pruebas de código, laboratorios de depuración y manejo de excepciones (como `semana-12/romper_a_proposito.md` y `crash_lab.py`), además de prácticas en Jupyter Notebook (`semana-13/ejercicios_semana_13.ipynb`).
- **`nomina_espagueti.py`:** Caso base en la raíz de `Python-PCEP/` orientado a practicar refactorización y código limpio.

---

## 🎯 Objetivos del Proyecto

1. Dominar los fundamentos de la programación (variables, operadores, estructuras de control, colecciones, funciones y excepciones) usando Python.
2. Obtener la práctica y fluidez técnica necesaria para superar con éxito la certificación **PCEP-30-02**.
3. Construir una base de código y ejercicios propios que sirva como referencia rápida en el futuro.

---

## 🛠️ Requisitos y Uso del Repositorio

### Requisitos mínimos
- **Python 3** instalado en tu sistema (desarrollado y probado con Python 3.14).
- **Jupyter** (o la extensión de Jupyter en VS Code) si deseas abrir y ejecutar el cuaderno `Python-PCEP/semana-13/ejercicios_semana_13.ipynb`.

### Flujo de estudio recomendado
1. Revisar y ejecutar los ejemplos base en `2026-01-Fundamentos-De-Python/01.Learn/`.
2. Completar los Drills (`Drill1` a `Drill70`) y entregables semanales en `2026-01-Fundamentos-De-Python/02.Doing/`.
3. Resolver los retos en `2026-01-Fundamentos-De-Python/03.Practice/` y repasar con los ejercicios de autoevaluación PCEP en `sprint7/`.
4. Reforzar cada semana con los ejercicios de certificación en `Python-PCEP/semana-1/` hasta `semana-13/`.
5. Integrar todo lo aprendido ejecutando y extendiendo el proyecto final en `2026-01-Fundamentos-De-Python/Project/proyecto_capstone.py`.

### Ejecución rápida
Desde la raíz del repositorio puedes ejecutar cualquier script con:

```bash
python Python-PCEP/semana-1/hola.py
```

O ejecutar el Proyecto Capstone del curso:

```bash
python 2026-01-Fundamentos-De-Python/Project/proyecto_capstone.py
```

*(En Windows, si usas el lanzador oficial, también puedes usar `py` en lugar de `python`).*

---

_¡El camino para dominar Python comienza aquí!_ 💻

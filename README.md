# Informe Web de Incidencias con FastAPI + Jinja2

## Estructura del Informe
El informe se genera mediante una aplicación FastAPI que renderiza plantillas Jinja2.
- **Backend (`main.py`)**: Define la lógica de negocio, la lista de incidencias y la ruta `/informe`.
- **Frontend (`templates/`)**:
    - `base.html`: Plantilla base con la estructura HTML común, estilos CSS y el layout.
    - `informe.html`: Plantilla específica que extiende `base.html` y muestra los filtros, el resumen, la tabla de incidencias y los gráficos.

## Filtros Usados
La aplicación permite filtrar las incidencias mediante parámetros query en la URL, accesibles a través de un formulario web:
1.  **Categoría**: Permite seleccionar entre "red", "hardware" o "software". Si no se selecciona ninguna, se muestran todas.
2.  **Gravedad Mínima**: Un filtro numérico (1-5) que muestra solo las incidencias con una gravedad igual o superior al valor introducido.

## Cálculos de Totales
En el endpoint `/informe`, se calculan los siguientes totales basados en las incidencias filtradas:
- **Total**: Número total de incidencias que cumplen los criterios de filtrado.
- **Resueltas**: Número de incidencias filtradas cuyo estado es "resuelta".
- **% Resueltas**: `(Resueltas / Total) * 100`.

## Modificación de la Plantilla (Mandatory Modification)
Se ha modificado la plantilla original (respecto al enunciado de partida teórico) para incluir **dos gráficos** en lugar de uno, y una mejor visualización de datos:
1.  **Gráfico de Barras**: Muestra la distribución de incidencias por categoría (Red, Hardware, Software).
2.  **Gráfico Circular (Pie Chart) - NUEVO**: Muestra la proporción de incidencias Abiertas vs Resueltas.
3.  **Indicador Visual**: Se ha añadido una clase CSS `high-severity` que resalta en negrita y rojo la gravedad de las incidencias críticas (gravedad >= 4) en la tabla.

## Ejecución
### Local
```bash
pip install -r requirements.txt
python3 -m uvicorn main:app --reload
```
Acceder a: `http://localhost:8000/informe`

### Docker
```bash
docker-compose up --build
```
Acceder a: `http://localhost:8000/informe`
# py-jinja-incidencias
# py-jinja-incidencias

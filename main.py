from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Datos de incidencias (Hardcoded)
INCIDENCIAS = [
    {"id": 1, "descripcion": "Fallo en router principal", "categoria": "red", "gravedad": 5, "estado": "abierta"},
    {"id": 2, "descripcion": "Pantalla azul en PC recepción", "categoria": "hardware", "gravedad": 3, "estado": "resuelta"},
    {"id": 3, "descripcion": "Error al guardar PDF", "categoria": "software", "gravedad": 2, "estado": "abierta"},
    {"id": 4, "descripcion": "Lentitud en la wifi invitados", "categoria": "red", "gravedad": 2, "estado": "resuelta"},
    {"id": 5, "descripcion": "Teclado no responde", "categoria": "hardware", "gravedad": 1, "estado": "resuelta"},
    {"id": 6, "descripcion": "Servidor de correo no responde", "categoria": "software", "gravedad": 5, "estado": "abierta"},
    {"id": 7, "descripcion": "Cable de red roto", "categoria": "red", "gravedad": 3, "estado": "resuelta"},
]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "base.html",
        {
            "request": request,
            "contenido": "<p>Ve a <a href='/informe'>/informe</a> para ver el informe de incidencias.</p>",
        },
    )


@app.get("/informe", response_class=HTMLResponse)
async def informe(
    request: Request,
    categoria: Optional[str] = Query(None, description="Filtrar por categoria (red, hardware, software)"),
    min_gravedad: int = Query(1, ge=1, le=5, description="Gravedad minima (1-5)"),
):
    incidencias_filtradas = []
    for incidencia in INCIDENCIAS:
        # Filtrar por categoria
        if categoria is not None and categoria != "" and incidencia["categoria"] != categoria:
            continue
        # Filtrar por gravedad minima
        if incidencia["gravedad"] < min_gravedad:
            continue
        incidencias_filtradas.append(incidencia)

    total_incidencias = len(incidencias_filtradas)
    resueltas = sum(1 for inc in incidencias_filtradas if inc["estado"] == "resuelta")
    porcentaje_resueltas = (resueltas / total_incidencias * 100) if total_incidencias > 0 else 0

    resumen = {
        "total": total_incidencias,
        "resueltas": resueltas,
        "porcentaje_resueltas": round(porcentaje_resueltas, 2),
    }

    # Datos para el grafico 1: Incidencias por Categoria
    categorias_posibles = ["red", "hardware", "software"]
    labels_categorias = [c.capitalize() for c in categorias_posibles]
    values_categorias = [sum(1 for inc in incidencias_filtradas if inc["categoria"] == c) for c in categorias_posibles]

    # Datos para el grafico 2 (Modificacion): Estado (Abierta vs Resuelta)
    estados_posibles = ["abierta", "resuelta"]
    labels_estados = [e.capitalize() for e in estados_posibles]
    values_estados = [sum(1 for inc in incidencias_filtradas if inc["estado"] == e) for e in estados_posibles]

    return templates.TemplateResponse(
        "informe.html",
        {
            "request": request,
            "incidencias": incidencias_filtradas,
            "resumen": resumen,
            "labels_categorias": labels_categorias,
            "values_categorias": values_categorias,
            "labels_estados": labels_estados,
            "values_estados": values_estados,
            "categoria": categoria,
            "min_gravedad": min_gravedad,
        },
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

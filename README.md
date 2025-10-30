# API Inventario - Pipeline de Testing Completo

Autor: **Lisandro Rueda Thomas**  
Asignatura: Codificación y Pruebas de Software - FESC  
Objetivo: Este proyecto implementa una API REST simple de inventario y un pipeline de testing profesional con Pytest, Coverage, Behave (BDD) y Locust (carga).

## 1. Requisitos previos
- Python 3.12+ instalado
- Poetry instalado (`pip install poetry` si no lo tienes)

## 2. Instalar dependencias
```bash
poetry install
```

## 3. Levantar la API localmente
```bash
poetry run python src/inventario/app.py
```

La API queda en: `http://localhost:5000`

## 4. Endpoints principales
### POST /api/productos
Crear producto JSON: `{ "nombre": "Laptop", "precio": 1200.0, "stock": 8 }`

### GET /api/productos
Lista todos los productos.

### PUT /api/productos/<id>/stock
Actualiza el stock de un producto existente.

### DELETE /api/productos/<id>
Elimina un producto por id.

## 5. Pruebas unitarias (Pytest + Coverage)
```bash
poetry run pytest --cov --cov-report=html
```

El reporte HTML queda en `htmlcov/index.html`. Meta del taller: **>=85%** de cobertura.

## 6. Pruebas BDD (Behave)
Antes de correr Behave, asegúrate de tener la API corriendo en otra terminal.

```bash
poetry run behave
```

## 7. Pruebas de carga (Locust)
```bash
poetry run locust -f test_carga.py --host=http://localhost:5000 --users=50 --spawn-rate=5
```

Abre la interfaz web que muestra Locust y mira métricas como:
- Response Time < 2s
- Error Rate < 1%
- 90th Percentile < 3s

## 8. Pipeline automático
```bash
make test
```

Eso ejecuta:
1. Pytest con cobertura
2. Behave (escenarios BDD)

---

Este proyecto cumple con los entregables pedidos en el taller:
- API Flask funcional con base de datos SQLite
- Pruebas unitarias automatizadas
- Cobertura HTML
- Escenarios BDD
- Script de carga con Locust
- Script `make test`

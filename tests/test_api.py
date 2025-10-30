import pytest
from inventario.app import app, db, Producto

@pytest.fixture
def cliente():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as cliente:
        with app.app_context():
            db.create_all()
        yield cliente
        with app.app_context():
            db.drop_all()

def test_crear_producto(cliente):
    res = cliente.post("/api/productos", json={"nombre": "Test", "precio": 10.0, "stock": 5})
    assert res.status_code == 201
    data = res.get_json()
    assert "id" in data

def test_listar_productos(cliente):
    cliente.post("/api/productos", json={"nombre": "Prod1", "precio": 10, "stock": 3})
    res = cliente.get("/api/productos")
    assert res.status_code == 200
    assert len(res.get_json()) == 1

def test_actualizar_stock(cliente):
    cliente.post("/api/productos", json={"nombre": "P", "precio": 10, "stock": 3})
    res = cliente.put("/api/productos/1/stock", json={"cantidad": 9})
    assert res.status_code == 200
    assert res.get_json()["mensaje"] == "Stock actualizado"

def test_actualizar_stock_producto_inexistente(cliente):
    res = cliente.put("/api/productos/999/stock", json={"cantidad": 9})
    assert res.status_code == 404

def test_eliminar_producto(cliente):
    cliente.post("/api/productos", json={"nombre": "Temp", "precio": 10, "stock": 3})
    res = cliente.delete("/api/productos/1")
    assert res.status_code == 200
    assert res.get_json()["mensaje"] == "Producto eliminado"

def test_eliminar_producto_inexistente(cliente):
    res = cliente.delete("/api/productos/999")
    assert res.status_code == 404

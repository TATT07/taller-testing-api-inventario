from locust import HttpUser, task, between

class UsuarioInventario(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def listar_productos(self):
        self.client.get("/api/productos")

    @task(1)
    def crear_producto(self):
        self.client.post("/api/productos", json={
            "nombre": "Producto Test",
            "precio": 99.99,
            "stock": 10
        })

    @task(2)
    def actualizar_stock(self):
        producto_id = 1
        self.client.put(f"/api/productos/{producto_id}/stock", json={"cantidad": 5})

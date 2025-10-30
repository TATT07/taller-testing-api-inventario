from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventario.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Producto(db.Model):
    __tablename__ = "productos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock,
        }

@app.route("/api/productos", methods=["POST"])
def crear_producto():
    data = request.get_json() or {}
    required = ["nombre", "precio", "stock"]
    if not all(k in data for k in required):
        return jsonify({"error": "Faltan campos requeridos"}), 400

    producto = Producto(
        nombre=data["nombre"],
        precio=data["precio"],
        stock=data["stock"],
    )
    db.session.add(producto)
    db.session.commit()
    return jsonify({"id": producto.id}), 201

@app.route("/api/productos", methods=["GET"])
def listar_productos():
    productos = Producto.query.all()
    return jsonify([p.to_dict() for p in productos]), 200

@app.route("/api/productos/<int:pid>/stock", methods=["PUT"])
def actualizar_stock(pid):
    producto = Producto.query.get(pid)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404

    data = request.get_json() or {}
    if "cantidad" not in data:
        return jsonify({"error": "Campo 'cantidad' requerido"}), 400

    producto.stock = data["cantidad"]
    db.session.commit()
    return jsonify({"mensaje": "Stock actualizado"}), 200

@app.route("/api/productos/<int:pid>", methods=["DELETE"])
def eliminar_producto(pid):
    producto = Producto.query.get(pid)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404

    db.session.delete(producto)
    db.session.commit()
    return jsonify({"mensaje": "Producto eliminado"}), 200

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

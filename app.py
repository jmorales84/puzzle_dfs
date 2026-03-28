from flask import Flask, request, jsonify
from flask_cors import CORS

# 👇 Importa tu lógica DFS
from Puzzle_Lineal_DFS import buscar_solucion_DFS, obtener_camino

app = Flask(__name__)

# 🔥 Permite conexión con index.html
CORS(app)

# ✅ Ruta base
@app.route("/")
def home():
    return "API Puzzle DFS funcionando "

# ✅ Ruta para resolver el puzzle
@app.route("/resolver", methods=["POST"])
def resolver():
    try:
        data = request.get_json()

        # Validar datos
        if not data:
            return jsonify({"error": "No se enviaron datos"}), 400

        inicio = data.get("inicio")
        objetivo = data.get("objetivo")

        if not inicio or not objetivo:
            return jsonify({"error": "Faltan datos"}), 400

        # Ejecutar DFS
        nodo_sol = buscar_solucion_DFS(inicio, objetivo)

        if nodo_sol:
            camino = obtener_camino(nodo_sol, inicio)

            return jsonify({
                "camino": camino,
                "pasos": len(camino),
                "mensaje": "Solución encontrada"
            })
        else:
            return jsonify({
                "error": "No hay solución"
            }), 404

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


#  Ejecutar app
if __name__ == "__main__":
    app.run(debug=True)
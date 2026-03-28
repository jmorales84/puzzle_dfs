from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from Puzzle_Lineal_DFS import buscar_solucion_DFS, obtener_camino

app = Flask(__name__)
CORS(app)

# SERVIR EL FRONT
@app.route("/")
def home():
    return send_from_directory('.', 'index.html')

# API
@app.route("/resolver", methods=["POST"])
def resolver():
    try:
        data = request.get_json()

        inicio = data.get("inicio")
        objetivo = data.get("objetivo")

        nodo_sol = buscar_solucion_DFS(inicio, objetivo)

        if nodo_sol:
            camino = obtener_camino(nodo_sol, inicio)

            return jsonify({
                "camino": camino,
                "pasos": len(camino)
            })
        else:
            return jsonify({"error": "No hay solución"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# PARA LOCAL
if __name__ == "__main__":
    app.run(debug=True)
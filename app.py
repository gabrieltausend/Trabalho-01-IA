
from flask import Flask, request, jsonify
from flask_cors import CORS
from dados import cidades, arestas
from grafo import Grafo
from a_estrela import a_estrela
from kruskal import kruskal
from utils import custo_rodovia

app = Flask(__name__)
CORS(app)

# criação do grafo
grafo = Grafo()
for a, b, p in arestas:
    grafo.add(a, b, p)
# rotas
@app.route("/")
def home():
    return jsonify({
        "status": "API rodando",
        "capitais": len(cidades)
    })

@app.route("/a-star", methods=["POST"])
def rota_a_star():
    data = request.json
    inicio = data["inicio"]
    destino = data["destino"]

    caminho, dist = a_estrela(grafo, inicio, destino)

    return jsonify({
        "caminho": caminho,
        "distancia": dist,
        "custo": custo_rodovia(dist)
    })

@app.route("/kruskal")
def rota_kruskal():
    mst, custo = kruskal(cidades, arestas)

    return jsonify({
        "arestas": mst,
        "custo_km": custo,
        "custo_implantacao": custo * 2000000
    })

if __name__ == "__main__":
    app.run(debug=True)
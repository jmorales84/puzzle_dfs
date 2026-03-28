from arbol import Nodo

def buscar_solucion_DFS(estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)

    while len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop()
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            return nodo

        dato_nodo = nodo.get_datos()

        hijo_izquierdo = Nodo([dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]])
        hijo_central = Nodo([dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]])
        hijo_derecho = Nodo([dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]])

        hijos = [hijo_izquierdo, hijo_central, hijo_derecho]

        for hijo in hijos:
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                hijo.set_padre(nodo)
                nodos_frontera.append(hijo)

        nodo.set_hijos(hijos)

    return None


def obtener_camino(nodo_solucion, estado_inicial):
    resultado = []
    nodo = nodo_solucion

    while nodo.get_padre() is not None:
        resultado.append(nodo.get_datos())
        nodo = nodo.get_padre()

    resultado.append(estado_inicial)
    resultado.reverse()

    return resultado


if __name__ == "__main__":
    inicio = [4,2,3,1]
    objetivo = [1,2,3,4]

    nodo_sol = buscar_solucion_DFS(inicio, objetivo)

    if nodo_sol:
        camino = obtener_camino(nodo_sol, inicio)
        print("Solución encontrada:")
        print(camino)
    else:
        print("No hay solución")
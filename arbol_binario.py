class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

    def es_hoja(self):
        return self.izq is None and self.der is None


class ArbolBinario:
    def __init__(self):
        self.raiz = None

    # ------------------ ADT: Insertar ------------------
    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
            return
        self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if valor == nodo.valor:
            return  # evita duplicados
        if valor < nodo.valor:
            if nodo.izq is None:
                nodo.izq = Nodo(valor)
            else:
                self._insertar(nodo.izq, valor)
        else:
            if nodo.der is None:
                nodo.der = Nodo(valor)
            else:
                self._insertar(nodo.der, valor)

    # ------------------ ADT: Buscar ------------------
    def buscar(self, valor):
        actual = self.raiz
        while actual is not None:
            if valor == actual.valor:
                return actual
            actual = actual.izq if valor < actual.valor else actual.der
        return None

    # ------------------ ADT: EsHoja ------------------
    def es_hoja(self, valor):
        n = self.buscar(valor)
        return n.es_hoja() if n else False

    # ------------------ ADT: Altura ------------------
    def altura(self):
        def _altura(n):
            if n is None:
                return -1     # convención: árbol vacío -1; solo raíz 0
            return 1 + max(_altura(n.izq), _altura(n.der))
        return _altura(self.raiz)

    # ------------------ ADT: Cantidad ------------------
    def cantidad(self):
        def _count(n):
            if n is None:
                return 0
            return 1 + _count(n.izq) + _count(n.der)
        return _count(self.raiz)

    # ------------------ ADT: Amplitud (BFS) ------------------
    def amplitud(self):
        if self.raiz is None:
            return []
        cola = [self.raiz]
        res = []
        while cola:
            actual = cola.pop(0)
            res.append(actual.valor)
            if actual.izq:
                cola.append(actual.izq)
            if actual.der:
                cola.append(actual.der)
        return res


# ------------------ Prueba rápida (para tu captura) ------------------
if __name__ == "__main__":
    arbol = ArbolBinario()
    for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        arbol.insertar(v)

    print("Cantidad:", arbol.cantidad())             # 9
    print("Altura:", arbol.altura())                 # 3
    print("Buscar 6:", arbol.buscar(6) is not None)  # True
    print("¿Es hoja 14?:", arbol.es_hoja(14))        # True
    print("Amplitud:", arbol.amplitud())             # [8, 3, 10, 1, 6, 14, 4, 7, 13]

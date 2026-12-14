import random


class Zona:
    """Un rectángulo del mapa. Se divide en dos zonas hasta ser pequeño."""

    MINIMO = 8  # tamaño mínimo de una zona

    def __init__(self, x, y, ancho, alto):
        self.x, self.y, self.ancho, self.alto = x, y, ancho, alto
        self.izq = self.der = None

    def dividir(self, rng):
        """Parte la zona en dos. Devuelve False si ya es demasiado pequeña."""
        puede_ancho = self.ancho >= 2 * self.MINIMO
        puede_alto = self.alto >= 2 * self.MINIMO
        if not (puede_ancho or puede_alto):
            return False

        # Corta por el lado más largo
        if puede_ancho and (not puede_alto or self.ancho >= self.alto):
            corte = rng.randint(self.MINIMO, self.ancho - self.MINIMO)
            self.izq = Zona(self.x, self.y, corte, self.alto)
            self.der = Zona(self.x + corte, self.y, self.ancho - corte, self.alto)
        else:
            corte = rng.randint(self.MINIMO, self.alto - self.MINIMO)
            self.izq = Zona(self.x, self.y, self.ancho, corte)
            self.der = Zona(self.x, self.y + corte, self.ancho, self.alto - corte)
        return True


class Mazmorra:
    def __init__(self, ancho=60, alto=24, semilla=None):
        self.ancho, self.alto = ancho, alto
        self.rng = random.Random(semilla)
        self.mapa = [["#"] * ancho for _ in range(alto)]

    def generar(self):
        raiz = Zona(0, 0, self.ancho, self.alto)
        self._construir(raiz)
        return self

    def _construir(self, zona):
        """Devuelve el centro de una sala de la zona (para poder conectarla)."""
        # DIVIDIR
        if not zona.dividir(self.rng):
            # CASO BASE: zona pequeña -> se dibuja una sala
            return self._crear_sala(zona)

        # VENCER: construir cada mitad
        centro_izq = self._construir(zona.izq)
        centro_der = self._construir(zona.der)

        # COMBINAR: unir las dos mitades con un pasillo
        self._pasillo(centro_izq, centro_der)
        return centro_izq

    def _crear_sala(self, zona):
        w = self.rng.randint(4, zona.ancho - 2)
        h = self.rng.randint(3, zona.alto - 2)
        x = zona.x + self.rng.randint(1, zona.ancho - w - 1)
        y = zona.y + self.rng.randint(1, zona.alto - h - 1)
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.mapa[j][i] = "."
        return x + w // 2, y + h // 2

    def _pasillo(self, a, b):
        (x1, y1), (x2, y2) = a, b
        for i in range(min(x1, x2), max(x1, x2) + 1):  # primero horizontal
            self.mapa[y1][i] = "."
        for j in range(min(y1, y2), max(y1, y2) + 1):  # luego vertical
            self.mapa[j][x2] = "."

    def __str__(self):
        return "\n".join("".join(fila) for fila in self.mapa)


if __name__ == "__main__":
    print(Mazmorra(semilla=random.randint(1, 1000)).generar())
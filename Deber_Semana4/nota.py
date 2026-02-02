class Nota:
    def __init__(self, cedula, tipo, valor):
        self.cedula = cedula
        self.tipo = tipo
        self.valor = float(valor)

    def estado(self):
        return "Aprobado" if self.valor >= 7 else "Reprobado"

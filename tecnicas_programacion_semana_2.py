class ArregloFloral:
    def __init__(self, nombre, tipo_flores, precio):
        self.nombre = nombre
        self.tipo_flores = tipo_flores
        self.precio = precio

    def mostrar_detalle(self):
        print("Nombre del arreglo:", self.nombre)
        print("Tipo de flores:", self.tipo_flores)
        print("Precio: $", self.precio)

    def calcular_total(self, costo_envio):
        total = self.precio + costo_envio
        return total


arreglo_cumpleanos = ArregloFloral(
    "Alegría especial",
    "Rosas y girasoles",
    18.50
)

arreglo_aniversario = ArregloFloral(
    "Detalle elegante",
    "Tulipanes y lirios",
    25.00
)


print("=== ARREGLO PARA CUMPLEAÑOS ===")
arreglo_cumpleanos.mostrar_detalle()
print("Total con envío: $", arreglo_cumpleanos.calcular_total(3.00))


print("\n=== ARREGLO PARA ANIVERSARIO ===")
arreglo_aniversario.mostrar_detalle()
print("Total con envío: $", arreglo_aniversario.calcular_total(4.00))
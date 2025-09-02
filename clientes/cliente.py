from datetime import datetime

class Cliente:
    total_clientes = 0

    def __init__(self, nombre: str, email: str, saldo: float = 0.0):
        self.nombre = nombre
        self.email = email
        self.saldo = saldo
        self.historial_compras = []
        Cliente.total_clientes += 1

    def __str__(self) -> str:
        return f"Cliente: {self.nombre} ({self.email}) - Saldo: ${self.saldo:.2f}"

    def recargar_saldo(self, monto: float) -> float:
        if monto <= 0:
            raise ValueError("El monto debe ser positivo.")
        self.saldo += monto
        return self.saldo

    def realizar_compra(self, producto: str, precio: float) -> bool:
        if precio <= 0:
            raise ValueError("Precio debe ser positivo.")
        if self.saldo < precio:
            return False
        self.saldo -= precio
        self.historial_compras.append({
            "producto": producto,
            "precio": precio,
            "fecha": datetime.now()
        })
        return True

    def mostrar_historial(self) -> str:
        if not self.historial_compras:
            return f"{self.nombre} no tiene compras registradas."
        lines = [f"Historial de {self.nombre}:"]
        for item in self.historial_compras:
            lines.append(f"- {item['producto']}: ${item['precio']:.2f} ({item['fecha'].strftime('%d/%m/%Y %H:%M')})")
        return "\n".join(lines)

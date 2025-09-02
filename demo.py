from clientes import Cliente

c = Cliente("Martin", "martin@mail.com", saldo=120)
print(c)
ok = c.realizar_compra("Camiseta", 90)
print("Compra ok:", ok)
print(c.mostrar_historial())

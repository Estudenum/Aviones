from ciudad import Ciudad
from avion import Avion
from asiento import Asiento
from vuelo import Vuelo
from asiento_implementado import AsientoImplementado
from cliente import Cliente
from pasaje import Pasaje

# # Crear ciudades
# origen = Ciudad("La Plata", "Buenos Aires", "Argentina")
# destino = Ciudad("Córdoba", "Córdoba", "Argentina")

# # Crear avión y asiento
# avion = Avion("Airbus A320", "FlyBondi")
# asiento1 = Asiento("1A", avion, "libre")
# avion.agregar_asiento(asiento1)

# # Crear vuelo
# vuelo = Vuelo(origen, destino, avion)

# # Crear asiento implementado
# asiento_imp = AsientoImplementado(vuelo)

# # Crear cliente
# cliente = Cliente("Gómez", "Lucía", "lucia.gomez@email.com")

# # Crear pasaje
# pasaje = Pasaje(cliente, asiento_imp)

# print(f"{pasaje.cliente.nombre} tiene un pasaje en el vuelo de {vuelo.origen.nombre} a {vuelo.destino.nombre}")

while True:
    respuesta = input("\n¿Desea ocupar un asiento? (S/N): ").strip().upper()
    
    if respuesta == "N":
        break
    elif respuesta == "S":
        Avion.mostrar_asientos_disponibles()
        numero = input("Ingrese el número de asiento que desea ocupar (ej. 1A): ").strip().upper()
        asiento_encontrado = None

        for asiento in Avion.asientos:
            if asiento.numero == numero:
                asiento_encontrado = asiento
                break

        if asiento_encontrado:
            if asiento_encontrado.estado == "libre":
                asiento_encontrado.estado = "ocupado"
                print(f"Asiento {numero} ha sido ocupado.")
            else:
                print(f"El asiento {numero} ya está ocupado.")
        else:
            print(f"No existe el asiento {numero}.")
    else:
        print("Respuesta inválida. Por favor ingrese S o N.")

# Mostrar resumen final
ocupados = sum(1 for asiento in Avion.asientos if asiento.estado == "ocupado")
print(f"\n✅ Total de asientos ocupados: {ocupados}")

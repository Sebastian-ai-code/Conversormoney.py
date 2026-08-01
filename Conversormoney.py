# conversorMonedas.py

print("=== CONVERSOR DE MONEDAS ===")
print("1. USD (Dólar estadounidense)")
print("2. EUR (Euro)")
print("3. THB (Baht tailandés)")
print("4. JPY (Yen japonés)")
print("5. KRW (Won surcoreano)")
print("6. AUD (Dólar australiano)")
print("7. PEN (Sol peruano)")
print("8. CAD (Dólar canadiense)")
print("9. VES (Bolívar venezolano)")
print("10. ARS (Peso argentino)")
print("11. Salir")

opcion = input("Seleccione una opción (1-11): ")

match opcion:
    case "1":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("USD:", round(pesos * 0.054, 2))

    case "2":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("EUR:", round(pesos * 0.046, 2))

    case "3":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("THB:", round(pesos * 1.76, 2))

    case "4":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("JPY:", round(pesos * 8.03, 2))

    case "5":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("KRW:", round(pesos * 74.5, 2))

    case "6":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("AUD:", round(pesos * 0.083, 2))

    case "7":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("PEN:", round(pesos * 0.20, 2))

    case "8":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("CAD:", round(pesos * 0.074, 2))

    case "9":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("VES:", round(pesos * 5.18, 2))

    case "10":
        pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
        if pesos < 0:
            print("Cantidad inválida.")
        else:
            print("ARS:", round(pesos * 71.0, 2))

    case "11":
        print("Gracias por usar el programa.")

    case _:
        print("Opción inválida.")

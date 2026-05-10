import random



def juego_interactivo():
    print("\nMonty Hall juego hecho en python \n")

    puertas = [1, 2, 3]
    ganadora = random.choice(puertas)

    eleccion = int(input("Elige una puerta (1, 2 o 3): "))

    print(f"\nHas elegido la puerta {eleccion}, ni tan mal eh, veamos que pasa")


    abiertas = [p for p in puertas if p != eleccion and p != ganadora]
    abierta = random.choice(abiertas)

    print(f"Abrire la puerta {abierta}, oh vaya habia una cabra, pero ya lo sabia\n")

    restante = [p for p in puertas if p != eleccion and p != abierta][0]

    cambiar = input(f"¿Quieres cambiar a la puerta {restante}? (si/no): ").lower()

    if cambiar == "si":
        eleccion_final = restante
        print("Has cambiado de puerta.\n")
    else:
        eleccion_final = eleccion
        print("Te quedas con tu elección.\n")

    print(f"La puerta ganadora era la {ganadora}")

    if eleccion_final == ganadora:
        print("Ganaste el coche, muy bien. Fue suerte?")
    else:
        print("JAJAJAJAJ, perdiste, no debiste hacer eso, o si? Caiste el la menor posibilidad?")

    return eleccion_final == ganadora  




def simulacion_montyhall(n=1000):
    print("\nQuieres ver una simulacion de 1000 intentos? Asi ves estadisticamente que es mejor cambiar\n")

    ganar_quedandose = 0
    ganar_cambiando = 0

    for _ in range(n):

        puertas = [1, 2, 3]
        ganadora = random.choice(puertas)
        eleccion = random.choice(puertas)

        abiertas = [p for p in puertas if p != eleccion and p != ganadora]
        abierta = random.choice(abiertas)

        restante = [p for p in puertas if p != eleccion and p != abierta][0]


        if eleccion == ganadora:
            ganar_quedandose += 1

        if restante == ganadora:
            ganar_cambiando += 1

    print(f"Simulaciones: {n}\n")

    print("📊 QUEDÁNDOSE:")
    print(f"  Ganó: {ganar_quedandose}")
    print(f"  %: {ganar_quedandose / n * 100:.2f}%\n")

    print("📊 CAMBIANDO:")
    print(f"  Ganó: {ganar_cambiando}")
    print(f"  %: {ganar_cambiando / n * 100:.2f}%\n")

    print("📌 Conclusión:")
    print("Cambiar gana aproximadamente el doble de veces, asi o mas claro? No mentira.")


juego_interactivo()

input("\nPulsa ENTER para ver la simulación estadística...")

simulacion_montyhall(1000)
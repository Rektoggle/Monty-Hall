import random

print("=== PROBLEMA DE MONTY HALL ===")
print()

# -------------------------------
# PARTE 1 -> PARTIDA INTERACTIVA
# -------------------------------

puertas = [1, 2, 3]

# Elegir aleatoriamente la puerta ganadora
puerta_ganadora = random.choice(puertas)

# El jugador elige una puerta
eleccion_jugador = int(input("Elige una puerta (1, 2 o 3): "))

print()
print("Has elegido la puerta", eleccion_jugador)

# Guardamos la elección inicial
eleccion_inicial = eleccion_jugador

# El presentador abre una puerta con cabra
puertas_posibles = []

for puerta in puertas:
    if puerta != eleccion_jugador and puerta != puerta_ganadora:
        puertas_posibles.append(puerta)

puerta_abierta = random.choice(puertas_posibles)

print("El presentador abre la puerta", puerta_abierta)
print("¡Había una cabra!")
print()

# Encontrar la otra puerta disponible
for puerta in puertas:
    if puerta != eleccion_jugador and puerta != puerta_abierta:
        nueva_puerta = puerta

# Preguntar si quiere cambiar
cambiar = input(f"¿Quieres cambiar a la puerta {nueva_puerta}? (si/no): ")

if cambiar.lower() == "si":
    eleccion_jugador = nueva_puerta
    print("Has cambiado de puerta.")
else:
    print("Te quedaste con tu puerta original.")

print()

# Mostrar si la elección inicial era correcta
if eleccion_inicial == puerta_ganadora:
    print("¡Tu elección inicial ya era la correcta!")
else:
    print("Tu elección inicial era incorrecta.")
    print("La mejor opción era cambiar.")

print()

# Resultado final
print("La puerta ganadora era la", puerta_ganadora)

if eleccion_jugador == puerta_ganadora:
    print("¡GANASTE EL COCHE!")
else:
    print("Perdiste. Había una cabra.")

# -----------------------------------------
# PARTE 2 -> SIMULACIÓN AUTOMÁTICA
# -----------------------------------------

print()
print("=== SIMULACIÓN AUTOMÁTICA ===")

numero_simulaciones = int(input("¿Cuántas simulaciones quieres ejecutar?: "))

# Contadores
elecciones_correctas_iniciales = 0
cambiar_era_correcto = 0

for i in range(numero_simulaciones):

    puertas = [1, 2, 3]

    # Puerta con coche
    puerta_ganadora = random.choice(puertas)

    # Elección aleatoria del jugador
    eleccion_jugador = random.choice(puertas)

    # Si eligió bien desde el principio
    if eleccion_jugador == puerta_ganadora:
        elecciones_correctas_iniciales += 1

    # Si eligió mal, cambiar era la mejor opción
    else:
        cambiar_era_correcto += 1

# Resultados
print()
print("=== RESULTADOS ===")
print("Número total de simulaciones:", numero_simulaciones)
print()

print("Veces que la elección inicial fue correcta:",
      elecciones_correctas_iniciales)

print("Veces que cambiar era la mejor opción:",
      cambiar_era_correcto)

print()

# Porcentajes
porcentaje_quedarse = (elecciones_correctas_iniciales / numero_simulaciones) * 100
porcentaje_cambiar = (cambiar_era_correcto / numero_simulaciones) * 100

print(f"Probabilidad de ganar quedándose: {porcentaje_quedarse:.2f}%")
print(f"Probabilidad de ganar cambiando: {porcentaje_cambiar:.2f}%")
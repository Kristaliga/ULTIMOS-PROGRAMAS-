#ARELLANO MARTINEZ LUIS FERNANDO 250152
# VARIABLES

usuarios_validos = 0
hombres = 0
mujeres = 0

# Mientras no se registren 5 usuarios válidos
while usuarios_validos < 5:
    genero = input(f"Ingrese el género del usuario {usuarios_validos + 1} (H/M): ").upper()

    # Validar la entrada del género 
    if genero == 'H':
        hombres += 1
        usuarios_validos += 1
    elif genero == 'M':
        mujeres += 1
        usuarios_validos += 1
    else:
        print("Entrada inválida. Por favor, ingrese 'H' para hombre o 'M' para mujer.")

# Imprimir los resultados
print("\nResultados:")
print(f"Hombres: {hombres}")
print(f"Mujeres: {mujeres}")
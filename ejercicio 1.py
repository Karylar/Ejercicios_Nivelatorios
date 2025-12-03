# Paso 1: Guardamos la contraseña correcta en una variable
contrasena_correcta = "admin123" 

# Paso 2: Pedimos al usuario que ingrese la contraseña
contrasena_ingresada = input("Por favor, ingresa la contraseña: ")

# Paso 3: Verificamos si son iguales
if contrasena_ingresada == contrasena_correcta:
    print(" Contraseña correcta. Acceso concedido.")
else:
    print(" Contraseña incorrecta. Acceso denegado.")

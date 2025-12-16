contrasena_correcta = "python123"
intentos = 3
while intentos > 0:
    contrasena = input("Introduce una contraseña: ")
    if contrasena != contrasena_correcta:
        print("Contraseña incorrecta.")
    else:
        print("Contraseña correcta.")
        break
    intentos -= 1
    print(f"Le quedan {intentos} intentos.")
#1
cliente = input("Hola, ingresa tu nombre: ")
productos = 0
total_descuento = 0
total_productos = 0

while not cliente.isalpha():
    print("El nombre solo puede contener letras (sin espacios)")
    cliente = input("Ingresa tu nombre nuevamente: ")

productos = input("Cuantos productos vas a comprar? ")
while not productos.isdigit() or int(productos) == 0:
    print("La cantidad debe ser numeros enteros y positivos")
    productos = input("Ingresa la cantidad nuevamente: ")

productos = int(productos)
resumen_productos = ""

for producto in range(productos):
    precio_producto = input(f"Ingrese el precio del producto {producto+1}: ")
    total_productos += int(precio_producto)
    tiene_descuento = ""
    
    while not tiene_descuento != "n" or tiene_descuento != "s":
        tiene_descuento = input("El producto tiene descuento? Si (S) / No (N): ").lower()

    if tiene_descuento == "s":
        total_descuento += float(precio_producto) * 0.1
    
    resumen_productos += f"Producto {producto+1} - Precio {precio_producto}    Descuento (S/N) {tiene_descuento}" + "\n"

promedio = total_productos / productos

print(f"Cliente: {cliente}")
print(f"Cantidad de productos: {productos}")
print(resumen_productos)
print("")
print(f"Total sin descuento: ${total_productos}")
print(f"Total con descuento: ${total_productos - total_descuento}")
print(f"Ahorro: ${total_descuento}")
print(f"Promedio por producto: ${promedio:.2f}")


#2
USUARIO = "alumno"
CONTRASEÑA = "python123"
MAX_INTENTOS = 3
intentos = 1
credenciales_correctas = False

while not credenciales_correctas and intentos <= MAX_INTENTOS:
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")
    
    if usuario == USUARIO and contraseña == CONTRASEÑA:
        print(f"Intento {intentos}/3 - Usuario: {usuario}")
        print(f"Clave: {contraseña}")
        print("Acceso concedido")
        print("")
        credenciales_correctas = True
    else:
        print(f"Intento {intentos}/3 - Usuario: {usuario}")
        print(f"Clave: {contraseña}")
        print("Error: credenciales inválidas")
        print("")
        if intentos == MAX_INTENTOS:
            print("Cuenta bloqueada")
        intentos += 1
        

while credenciales_correctas:
    print("1) Estado    2) Cambiar clave    3) Mensaje  4) Salir")
    seleccion = input("Eliga una opción: ")

    while not seleccion.isdigit():
        print("Error: Ingrese un número válido")
        seleccion = input("Eliga una opción: ")

    if int(seleccion) == 1:
        print("Inscripto")
    elif int(seleccion) == 2:
        nueva_contraseña = input("Nueva clave: ")
        while not len(nueva_contraseña) >= 6:
            print("Error: mínimo 6 caracteres")
            nueva_contraseña = input("Nueva clave: ")

    elif int(seleccion) == 3:
        print("El éxito es la suma de pequeños esfuerzos repetidos día tras día. — Robert Collier")
    elif int(seleccion) == 4:
        break
    else:
        print("Error: opción fuera de rango")



#3
operador = ""
turnos_lunes = ""
turnos_martes = ""
pacientes_turno_lunes = ""
pacientes_turnos_martes = ""
turnos_ocupados_lunes = 0
turnos_ocupados_martes = 0
MAX_TURNOS_LUNES = 4
MAX_TURNOS_MARTES = 3

while not operador.isalpha():
    operador = input("Ingresa tu nombre: ")

while operador:
    print("1. Reservar turno \n2. Cancelar turno \n3. Ver agenda del día \n4. Ver resumen general \n5. Cerrar sistema")
    opcion = input("Seleccione una opción: ")

    while not opcion.isdigit():
        opcion = input("Seleccione una opción según su número: ")

    if int(opcion) == 1:
        dia = input("Elige un día 1. Lunes, 2. Martes: ")
        while not (dia.isdigit() and (int(dia) == 1 or int(dia) == 2)):
            dia = input("Elige un día 1. Lunes, 2. Martes: ")

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Nombre del paciente: ")
        
        if int(dia) == 1 and turnos_ocupados_lunes <= MAX_TURNOS_LUNES:
            if paciente in pacientes_turno_lunes:
                print("Ya existe un turno para este paciente ese día")
            else:
                turnos_ocupados_lunes += 1
                turnos_lunes += f"lunes{turnos_ocupados_lunes}, "
                pacientes_turno_lunes += f"{paciente},"
                print(turnos_lunes)
        elif int(dia) == 2 and turnos_ocupados_martes <= MAX_TURNOS_MARTES:
            if paciente in pacientes_turnos_martes:
                print("Ya existe un turno para este paciente ese día")
            else:
                turnos_ocupados_martes += 1
                turnos_martes += f"martes{turnos_ocupados_martes}, "
                pacientes_turnos_martes += f"{paciente},"
    elif int(opcion) == 2:
        dia = input("Elige un día 1. Lunes, 2. Martes: ")
        while not (dia.isdigit() and (int(dia) == 1 or int(dia) == 2)):
            dia = input("Elige un día 1. Lunes, 2. Martes: ")
        
        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Nombre del paciente: ")

        if paciente in pacientes_turno_lunes:
            
            turnos_lunes = turnos_lunes.replace(f"lunes{turnos_ocupados_lunes}, ", "")
            pacientes_turno_lunes = pacientes_turno_lunes.replace(f"{paciente}", "")

            for i in range(turnos_ocupados_lunes):
                turnos_lunes = turnos_lunes.replace(f"lunes{turnos_ocupados_lunes}, ", f"lunes{turnos_ocupados_lunes-1}")

            turnos_ocupados_lunes -= 1
            print(turnos_lunes)
    elif int(opcion) == 3:
        print("Listado turnos Lunes:")
        for i in range(MAX_TURNOS_LUNES):
            print(f"Turno {i+1}") if i in range(turnos_ocupados_lunes) else print(f"Turno {i+1} (libre)")
        print("")
        print("Listado turnos Martes:")
        for i in range(MAX_TURNOS_MARTES):
            print(f"Turno {i+1}") if i in range(turnos_ocupados_martes) else print(f"Turno {i+1} (libre)")
    elif int(opcion) == 4:
        print("Resumen:")
        print(f"Turnos: \nLunes: {turnos_ocupados_lunes} turnos ocupados || {MAX_TURNOS_LUNES-turnos_ocupados_lunes} turnos libres")
        print(f"Turnos: \nMartes: {turnos_ocupados_martes} turnos ocupados || {MAX_TURNOS_MARTES-turnos_ocupados_martes} turnos libres")
        print("")
        
        if turnos_ocupados_lunes == turnos_ocupados_martes:
            print("Hay equidad en los turnos ambos dias")
        else:
            print("Hay mayor cantidad de turno los Lunes") if turnos_ocupados_lunes > turnos_ocupados_martes else print("Hay mayor cantidad de turno los Martes")
    elif int(opcion) == 5:
        break
    else:
        print("Elige una opción dentro del menú")


#4
import random

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
LETRAS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

cerradura_forzada = 0
agente = ""

while not agente.isalpha():
    agente = input("Ingrese el nombre del agente: ")

while (energia > 0 and tiempo > 0 and cerraduras_abiertas < 3) and not ((energia <= 0 or tiempo <= 0) or cerraduras_abiertas == 3 or alarma == True and tiempo <=3):
    print(f"Estado actual:\n -Energia: {energia}\n -Tiempo:{tiempo}\n -Cerraduras abiertas: {cerraduras_abiertas}")
    print("1. Forzar cerradura \n2. Hackear panel \n3. Descansar")
    opcion = input("Elige un movimiento: ")

    while not opcion.isdigit():
        opcion = input("Elige un movimiento correcto: ")
    
    
    if int(opcion) == 1:
        energia -= 20
        tiempo -= 2
        cerradura_forzada += 1

        if cerradura_forzada == 3:
            alarma = True
            print("La alarma ha sido activada!")
        elif not alarma and energia < 40:
            numero_azar = input("Ingresa un número entre 1 y 3: ")
            while not (numero_azar.isdigit() and int(numero_azar) <= 3):
                numero_azar = input("Te estoy vigilando, ingresa un número entre 1 y 3: ")
            if int(numero_azar) == 3:
                    alarma = True
            else:
                cerraduras_abiertas += 1
        else:
            cerraduras_abiertas += 1
    elif int(opcion) == 2:
        energia -= 10
        tiempo -= 3
        cerradura_forzada = 0 if cerradura_forzada > 1 else cerradura_forzada

        for i in range(4):
            print("Procesando...")
            codigo_parcial += random.choice(LETRAS)
        
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1

    elif int(opcion) == 3:
        energia += 15
        tiempo -= 1
        cerradura_forzada = 0 if cerradura_forzada > 1 else cerradura_forzada

        if alarma:
            energia -= 10
    else:
        print("Elige un movimiento adecuado")
    
    if cerraduras_abiertas == 3:
        print("Victoria!")
        print("Has logrado abrir la bóveda!")
    elif energia <= 0 or tiempo <= 0:
        print("Derrota!")
        print("No conseguiste abrir la bóveda!")
    elif alarma == True and tiempo <=3:
        print("Derrota!")
        print("La bóveda ha sido bloqueada!")


#5
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
daño_base_gladiador = 15
daño_base_enemigo = 12
turno_gladiador = True


print("--- BIENVENIDO A LA ARENA ---")

nombre_gladiador = input("Nombre del Gladiador: ")
while not nombre_gladiador.isalpha():
    print("Error: Solo se permiten letras.")
    nombre_gladiador = input("Nombre del Gladiador: ")

print("=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:

    if turno_gladiador:
        print(f"{nombre_gladiador} (HP: {vida_gladiador})  vs Enemigo (HP: {vida_enemigo})  |  Pociones:{pociones}")
        print("")
        print("Elige una accion:\n 1. Ataque Pesado\n 2. Ataque Veloz\n 3. Curar")
        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")
        
        while int(opcion) > 3:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")
        
        if int(opcion) == 1:
            ataque = daño_base_gladiador * 1.5 if vida_enemigo < 20 else daño_base_gladiador
            vida_enemigo -= ataque
            print(f"¡Atacaste al enemigo por {ataque} puntos de daño!")
            turno_gladiador = False
        elif int(opcion) == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print(f"> Golpe conectado por 5 de daño")
            turno_gladiador = False
        else:
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
            else:
                print("¡No quedan pociones!")
            turno_gladiador = False
    else:
        vida_gladiador -= daño_base_enemigo
        print(f"¡El enemigo te atacó por {daño_base_enemigo} puntos de daño!")
        turno_gladiador = True
        print("=== NUEVO TURNO ===")

    if vida_gladiador > 0:
        print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
    elif vida_gladiador <= 0:
        print("DERROTA. Has caído en combate." )


    
    













        
    



    
#Tema 08: Estructuras Condicionales

# nota = int(input("Ingrese la Nota: "))

# if nota >= 10:
#     print("Aprobo")
# elif nota >= 7:
#     print("Aprobaste apenas")
# elif nota >= 5:
#     print("Subsanacion")
# elif nota >= 3:
#     print("Desaprobaste")
# else:
#     print("No estudies mas")
    

#Ejemplo de estructura condicional
""" Desarolla un programa que solicite tus datos (nombre, apellido, pais, edad)
Aplicar estructura condicional para saber si eres mayor o menor de edad.
Finalmente, mostrat en pantalla un mesaje amigable usando f-strings """

# nombre = input("Ingrese su nombre: ")
# apellido = input("Ingrese su apellido: ")
# pais = input("Ingrese su pais de origen: ")
# edad = int(input("Ingrese su edad: "))

# if edad >= 18:
#     # print(f"Hola {nombre} {apellido}, su pais de origen es {pais} y usted es mayor de edad")
#     mensaje = (f"Hola {nombre} {apellido}, su pais de origen es {pais} y usted es mayor de edad")
# else:
#     # print(f"Hola {nombre} {apellido}, su pais de origen es {pais} y usted es menor de edad")
#     mensaje = (f"Hola {nombre} {apellido}, su pais de origen es {pais} y usted es menor de edad")

# print(mensaje)



#Ejemplo de estructura condicional con mas condiciones y operador logico
# Operador logico and
# edad = int(input("Ingresa tu edad: "))
# entrada = True

# if edad >= 18 and entrada == True:
#     print("Bienvenido a la discoteca")
# else:
#     print("No puedes pasar")


# Operador logico or
# edad = int(input("Ingresa tu edad: "))
# entrada = False

# if edad >= 18 or entrada == True:
#     print("Bienvenido a la discoteca")
# else:
#     print("No puedes pasar")
    
    
# Condiciones Anidadas
# nombre = input("Ingrese su Nombre: ")
# edad = int(input("Ingresa tu edad: "))

# if edad >= 18:
#     print("Adelante, ahora muestra tu entrada VIP")
#     entrada_vip = input("¿Eres VIP? (Si/No): ")
#     if entrada_vip == "Si":
#         print("Bienvenido a VIP")
#         solicitud_carta = input("Deseas ver la carta? (Si/No): ")
#         if solicitud_carta == "Si":
#             print("=== MENU DE LA CARTA ===")
#             print("1. Ceviche")
#             print("2. Coctel")
#             print("3. Bandeja Paisa")
#             print("4. Tacos")
#             print("5. Picante de Huevo")
#             print("6. Salir")
#             opcion_menu = int(input(f"Ingrese la opcion señor {nombre} \n"))
            
#             if opcion_menu == 1:
#                 print("Aqui tiene su ceviche")
#             elif opcion_menu == 2:
#                 print("Aqui tiene su coctel")
#             elif opcion_menu == 3:
#                 print("Aqui tiene su bandeja paisa")
#             elif opcion_menu == 4:
#                 print("Aqui tiene sus tacos")
#             elif opcion_menu == 5:
#                 print("Aqui tiene su picante de huevo")
#             elif opcion_menu == 6:
#                 print(f"Adios señor {nombre}")
#             else:
#                 print("Ingresa una opcion de menu")
                
#         else:
#             print(f"De acuerdo señor{nombre}")
#             print("Adios")
#     else:
#         print("No puedes entrar a sala VIP")
# else:
#     print("Eres menor de edad")
    


#Tema 09: Bucles
#Blucle While

#Forma 1 de salir de un Bucle
# numero = 0
# while numero < 5:
#     print(numero)
#     numero +=1


#Forma 2 de salir de un Bucle
numero = 0
while numero < 5:
    print(numero)
    numero +=1
    
    if numero == 3:
        break


# Pendiente en bucle while
# Pass
""" pass es una instrucción que le indica a Python que no haga absolutamente nada.
Se utiliza cuando necesitamos escribir una estructura de código, pero todavía
no queremos desarrollar su contenido. 

Ejemplo1 Util dentro de condicional:
edad = 20
if edad >= 18:
    pass
print("Programa finalizado")


Ejemplo2 Creando una Función pendiente:
def registrar_usuario():
    pass
print("Sistema iniciado")
"""

# Continue
""" continue es una instrucción que permite saltar la iteración actual de un ciclo y
pasar directamente a la siguiente. Se utiliza principalmente en los ciclos for y while.
A diferencia de pass, continue sí modifica el comportamiento del ciclo.

Ejemplo 1: utilizando continue en un ciclo for
Imagina que queremos imprimir los números del 1 al 5, pero queremos saltarnos el número 3.

for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero) 
    
    
Ejemplo 2: utilizando continue con números pares
Supongamos que queremos imprimir únicamente los números impares del 1 al 10

for numero in range(1, 11):
    if numero % 2 == 0:
        continue
    print(numero)
"""
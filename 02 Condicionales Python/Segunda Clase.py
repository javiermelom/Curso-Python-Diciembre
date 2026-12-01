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
edad = int(input("Ingresa tu edad: "))
entrada = True

if edad >= 18 and entrada == True:
    print("Bienvenido a la discoteca")
else:
    print("No puedes pasar")


# Operador logico or
edad = int(input("Ingresa tu edad: "))
entrada = False

if edad >= 18 or entrada == True:
    print("Bienvenido a la discoteca")
else:
    print("No puedes pasar")
    
    
# Condiciones Anidadas

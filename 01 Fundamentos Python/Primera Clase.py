""" 
PRIMERA CLASE DE PYTHON PERÚ
Date: 28/11/2026
"""
# Tema 01: Funcion Print y comentarios

print("Hola grupo")
print("20" + "20")#concatenas

#funcion print con dos argumentos separados por coma
print("Esta es mi edad :", 39)
#comentario en comillas triples de varias lineas
print("""
      hola
      este es
      el primer
      programa
      """)
print("hola" \
      " este es" \
      " el primer " \
      "programa")
print()

# comentar lineas de codigo seleccionadas CONTROL K + CONTROL C
# descomentar lineas de codigo CONTROL K + CONTROL U
# Comentar o Descomentar en bloque SHIFT + ALT + A



#Tema 02: TIPOS DE DATOS
#str - String = Texto
print("Hola Mundo")
print(type("Hola Mundo"))
#int - Integer = Enteros
print(20+20)
print(type(20+20))
#float - Float = Decimales
print(2.56)
print(type(2.56))
#bool - BOOL = Boleanos (True or False)
print(10 == 10)
print(type(10 == 10))


#Tema 03: Operadores Aritmeticos
print(20 + 20) #Suma
print(20 * 20) #Multiplicacion
print(20 - 20) #Resta
print(10 / 2) #Division
print(10 // 2) #Division Entera
print(10 % 3) #Operador Modulo



#Tema 04: Operadores de Comparacion
print(10 == 10) #Es igual que
print(10 > 5) #Es mayor que
print(10 < 5) #Es menor que
print(10 <= 5) #Es menor o igual que
print(10 >= 5) #Es mayor o igual que
print(10 != 5) #Distinto que




#Tema 05: Variables

#Creando Variables
nombre = "Javier"
edad = 39
altura = 1.70
dinero = 12367.25663

#Mostrando variables en pantalla
print(nombre,edad,altura)

#Combinando valores y variables en print()
print("El nombre es:", nombre, "y la edad es:",edad, "y la altura es:",altura)

#Uso de f-Strings
print(f"El nombre es {nombre} la edad {edad} y la altura es {altura}")
print(f"Mi dinero es {dinero:.2f}") #Me responde con dos decimales


#Tema 06: Entrada de datos

nombre = input("Ingresa tu nombre: ")
ciudad = input("Ingresa tu ciudad: ")
print(f"Mi nombre es {nombre} y vivo en {ciudad}")

#Tema 07: Conversion de datos
int()
num1 = int(input("Ingrese numero 1: "))
num2 = float(input("Ingrese numero 2: "))
resultado = num1 + num2
print(f"La suma de los dos numeros es: {resultado}")

#Snake case
doctor_patologia = "Juan Perez"

#Tema 08: Estructuras Condicionales
nota = 15
if nota >= 11:
      print("Aprobo")

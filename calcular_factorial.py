#Defina una función calcular_factorial(n)
#Use un ciclo for para calcular el factorial
#Solicite el número al usuario y muestre el resultado
from selectors import SelectSelector

print("==Calculadora de factorial==")
numero=int(input("Ingrese un numero:"))
if numero<0:
          print("error")
else:
 factorial=1
 for i in range(1,numero+1):
     factorial = factorial * i
    # print(f"\nfactorial de {numero} es:{factorial}")
     print(f"{numero}!={factorial}")


import sys
if len (sys.argv) != 2:
    sys.exit("Uso: python suma.py NUMERO")
numero1= float(sys.argv[1])
numero2= float(sys.argv[2])
resultado= numero1+numero2
print("La suma es:", resultado)
print('REQUISITOS: ')
print('- Mínimo 8 caracteres')
print('- Al menos una letra ')
print('- Al menos un numero')
print('- Al menos un caracter especial')
print('- No puede contener espacios')

nombre = input('ingresa tu nombre de usuario: ')

espacio_en = nombre.find(' ')

contar_caracteres = len(nombre)

encontro_numero = False

encontro_letra = False

encontro_especial = False

for letras in nombre:
    if letras.isalpha():
        encontro_letra = True

for recorrer in nombre:
    if recorrer.isnumeric():
        encontro_numero = True
    
for especial in nombre:
    if not especial.isalpha() and not especial.isnumeric() and not especial == ' ':
        encontro_especial = True
        
if (
    contar_caracteres >= 8
    and espacio_en == -1 
    and encontro_numero == True
    and encontro_letra == True
    and encontro_especial == True
):
    print('usuario valido')
else:
    print('usuario no valido')

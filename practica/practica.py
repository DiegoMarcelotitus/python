"""
mi_lista=[0,1,2,3]
print(mi_lista)


# This code creates a list of integers from 0 to 10 and prints it
# The list comprehension iterates over a range object that generates numbers from 0 to 10   
list = [ i for i in range(11)]
print(list)


# This code creates a lista of integers from + 1 empezando del 0
litis = [ i + 1 for i in range(15)] 
print(litis)


# This code creates a list of integers from 0 to 9, each multiplied by 2
mult =[ i *2 for i in range(10)]
print(mult)
# lamdba function 
suma = lambda a,b : a+b
print(suma(5,7))

suma2 =lambda a: a + 10
print(suma2(55))

long_diego = lambda diego: len(diego) > 6
print(long_diego("Python"))
print(long_diego("Moure"))


"""
#validacion email
#en este caso se tradujo todo a una lista
#para buscar caracteres @ y '.'

def validar_email(email):
    tiene_arroba = False
    tiene_punto = False 
    
    for caracter in email:
        if caracter == '@':
            tiene_arroba= True
            break
    
    for caracter in email:
        if caracter == '.':
            tiene_punto= True
            break
            
    return tiene_punto and tiene_arroba
        


if __name__ == "__main__":
    print('este es un validador de emails. Usando listas')
    print( 'Ingrese un email para validar si es correcto')
    correo= input('Ingrese email a validar')
    
    print("Email válido: ",validar_email(correo))
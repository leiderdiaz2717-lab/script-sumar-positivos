def sumar_positivos(lista):
    """
    Suma los numeros positivos de una lista.
    """
    suma=0
    for n in lista:
        if n>0:
            suma=suma+n   # suma si es positivo
    return suma

# prueba
resultado = sumar_positivos([1,-2,3,4,-5])
print("Resultado:",resultado)

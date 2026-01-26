# Problema : A sequência contém vários números. Você deve ordená-la, mas em ordem crescente de valor absoluto. Por exemplo, a sequência (-20, -5, 10, 15) será ordenada da seguinte forma: (-5, 10, 15, -20). Sua função deve retornar a lista ou tupla ordenada .

def checkio(values: list) -> list:
    # your code here
    lista = []
    for i in range(len(values)):
        if values[i] < 0:
            lista.append(values[i])
            values[i] *= -1
    for i in range(len(values)):
        for j in range(i+1,len(values)):
            if values[i] > values[j]:
                s = values[i]
                values[i] = values[j]
                values[j] = s
                
    for i in range(len(values)):
        for j in range(len(lista)):
            if (values[i] * -1) == lista[j]:
                values[i] *= -1
            
                
        
    return values


print("Example:")
print(checkio([-20, -5, 10, 15]))

# These "asserts" are used for self-checking
assert checkio([-20, -5, 10, 15]) == [-5, 10, 15, -20]
assert checkio([1, 2, 3, 0]) == [0, 1, 2, 3]
assert checkio([-1, -2, -3, 0]) == [0, -1, -2, -3]

print("The mission is done! Click 'Check Solution' to earn rewards!")

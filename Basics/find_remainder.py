"""
Desafio: Encontrar o resto da divisão entre dois números inteiros
Plataforma: py.CheckIO
Objetivo: Praticar operadores aritméticos e uso do operador módulo (%)
"""

def find_remainder(dividend: int, divisor: int) -> int:
    # your code here
    return dividend % divisor


# Exemplos e testes locais
print("Example:")
print(find_remainder(3, 2))

# Testes usados para validação da lógica
assert find_remainder(10, 3) == 1
assert find_remainder(14, 4) == 2
assert find_remainder(27, 4) == 3
assert find_remainder(10, 5) == 0
assert find_remainder(10, 1) == 0
assert find_remainder(5, 7) == 5
assert find_remainder(7, 5) == 2

print("The mission is done! Click 'Check Solution' to earn rewards!")

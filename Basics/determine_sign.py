"""
Desafio: Determinar se um número é positivo, negativo ou zero
Plataforma: py.CheckIO
Objetivo: Praticar lógica condicional e comparação de valores numéricos
"""

def determine_sign(num: int) -> str:
    # your code here
    if num > 0:
        return "positive"
    elif num < 0:
        return "negative"
    else:
        return "zero"


# Exemplos e testes locais
print("Example:")
print(determine_sign(11))

# Testes usados para validação da lógica
assert determine_sign(5) == "positive"
assert determine_sign(0) == "zero"
assert determine_sign(-10) == "negative"
assert determine_sign(1) == "positive"
assert determine_sign(-1) == "negative"
assert determine_sign(999) == "positive"
assert determine_sign(-1000) == "negative"
assert determine_sign(123456789) == "positive"
assert determine_sign(-987654321) == "negative"
assert determine_sign(2) == "positive"

print("The mission is done! Click 'Check Solution' to earn rewards!")

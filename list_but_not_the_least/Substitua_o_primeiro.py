#Problema: Em uma determinada sequência, o primeiro elemento deve se tornar o último. Uma sequência vazia ou com apenas um elemento deve permanecer inalterada.

from collections.abc import Iterable


def replace_first(items: list) -> Iterable:
    # your code here
    if len(items) > 1:
        for i,e in enumerate(items):
            if i == 0:
                items.append(e)
                items.remove(e)
                return items
                
    else:
        return items

# These "asserts" are used for self-checking
print("Example:")
print(list(replace_first([1, 2, 3, 4])))

assert replace_first([1, 2, 3, 4]) == [2, 3, 4, 1]
assert replace_first([1]) == [1]
assert replace_first([]) == []

print("The mission is done! Click 'Check Solution' to earn rewards!")
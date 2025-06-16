def func(lista):
    return list(set(lista))

a = ['abc', 'abc', 'abc', '123', 'abc', '123', '123']
print(func(a))

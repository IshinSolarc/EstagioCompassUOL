def my_map(list, f):
    return [f(i) for i in list]
    
def quadrado(a):
    return a ** 2
    
entrada = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(my_map(entrada, quadrado))

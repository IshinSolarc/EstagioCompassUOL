def func(*args, **kwargs):
    for arg in args:
        print(arg)
    for arg, valor in kwargs.items():
        print(valor)

func(1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)

import hashlib

while True:
    entrada = input("Insira uma string(Digita x para sair): ")
    if entrada.lower() == 'x':
        print("Saindo do programa.")
        break

    entrada_hash = hashlib.sha1(entrada.encode())
    print(f"Hash SHA-1: {entrada_hash.hexdigest()}")

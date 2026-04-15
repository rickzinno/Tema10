# Dicionario completo
pessoa = {
    "nome": "Ana",
    "idade": 20,
    "cidade": "Sao Paulo",
}
print(f"Original: {pessoa}")

# METODO 1: del - remove a chave (nao retorna o valor)

# METODO 2: pop() - remove a chave e RETORNA o valor)

# METODO 3: popitem() - remove e retorna o ULTIMO par
chave_removida, valor_removido = pessoa.popitem()
print(f"Apos popitem(): {pessoa}")
print(f"Ultimo par removido: {chave_removida}:{valor_removido}")
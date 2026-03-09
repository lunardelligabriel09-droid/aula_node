# Teste Tupla / tupla certo
print('\n ---Teste tupla---\n')
a = ('Sp')
b = ('Sp',)
print(type(a))
print(type(b))

# tupla certo
print('\n ---Tupla certo---\n')
ponto = (5, 9)
x, y = ponto
print('x:', x)
print('y:', y)

# Alunos 
print('\n ---Alunos---\n')
alunos = [
    ('Ana', 8.5),
    ('Bruno', 6.0),
    ('Carla', 9.0)
]

for nome, nota in alunos:
    print(nome, 'tirou', nota)

# Ranking
print('\n ---ranking---\n')

raking = []
# cadastrar 5 alunos
for _ in range(3):
    Nome = input('Nome: ').strip()
    Nota = float(input('Nota: ').replace(',','.'))
    raking.append((Nome, Nota))

# Ordenar por nota

raking_orrdenado = sorted(raking, key=lambda x: x[1], reverse=True)
print('===Top3===')
for i, (Nome, Nota) in enumerate(raking_orrdenado[:3], start=1):
    print(f'{i} {Nome} = {Nota}')

# Cardapio

carpadio = [('Coxinha', 6.0), ('Suco', 5.5)]

soma = 0
for prod, preco in carpadio:
    soma += preco

print('Total:', soma)

mais_caro = max(carpadio, key=lambda x: x[1])
print('Mais caro:', mais_caro)


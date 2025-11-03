import random

computador = random.randint(0,5)
escolhido = (int(input('escolha um numero: ')))
print(f'o meu numero foi {computador} e o seu foi {escolhido}')
if computador == escolhido:
    print('parabens vc ganhou deu')
else:
    print('que pena vc perdeu')
print('BOM JOGO! VAMOS DE NOVO!')
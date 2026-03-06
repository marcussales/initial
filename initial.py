cartasJogadorUm = []
cartasJogadorDois = []
baralho = ['A♠', 'A♥', 'A♦', 'A♣', '2♠', '2♥', '2♦', '2♣', '3♠', '3♥', '3♦', '3♣', '4♠', '4♥', '4♦', '4♣', '5♠', '5♥', '5♦', '5♣', '6♠', '6♥', '6♦', '6♣', '7♠', '7♥', '7♦', '7♣', '8♠', '8♥', '8♦', '8♣', '9♠', '9♥', '9♦', '9♣', '10♠', '10♥', '10♦', '10♣', 'J♠', 'J♥', 'J♦', 'J♣', 'Q♠', 'Q♥', 'Q♦', 'Q♣', 'K♠', 'K♥', 'K♦', 'K♣']

def cria_baralho(numeroDeBaralhos = 1):
      baralho = ['A♠', 'A♥', 'A♦', 'A♣', '2♠', '2♥', '2♦', '2♣', '3♠', '3♥', '3♦', '3♣', '4♠', '4♥', '4♦', '4♣', '5♠', '5♥', '5♦', '5♣', '6♠', '6♥', '6♦', '6♣', '7♠', '7♥', '7♦', '7♣', '8♠', '8♥', '8♦', '8♣', '9♠', '9♥', '9♦', '9♣', '10♠', '10♥', '10♦', '10♣', 'J♠', 'J♥', 'J♦', 'J♣', 'Q♠', 'Q♥', 'Q♦', 'Q♣', 'K♠', 'K♥', 'K♦', 'K♣']
      mostrarBaralho()
      novoBaralho = baralho * numeroDeBaralhos
      baralho = novoBaralho
      print(f'Novo baralho: {baralho}')


def mostrarBaralho():
      print(f'Há {len(baralho)} cartas no baralho')
      print(f'São elas {baralho}')

def embaralhar():
      import random
      random.shuffle(baralho)
      

def dar_cartas(numeroCartas):
      for i in range(numeroCartas):
            cartasJogadorUm.append(baralho[i])
            baralho.remove(baralho[i])
      for i in range(numeroCartas):
            cartasJogadorDois.append(baralho[i])
            baralho.remove(baralho[i])
      
def mostrarJogadores():            
      print(f'O jogador 1 possui {len(cartasJogadorUm)} cartas, são elas: {cartasJogadorUm}')
      print(f'O jogador 2 possui {len(cartasJogadorDois)} cartas, são elas: {cartasJogadorDois}')

cria_baralho()
embaralhar()
dar_cartas(5)
mostrarBaralho()
mostrarJogadores()
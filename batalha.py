from pokemons import Pokemons as poke
from pokemons import moves as golpes
from efetividade import tipos
import random as r


# def calcular_dano(atacante, defensor, golpe):
#     poder = golpes[golpe]['poder']

#     dano = ((atacante["ataque"] * poder) / defensor["defesa"])

#     return int(dano)

def calcular_efetividade(tipo_golpe, tipos_defensor):
    multi = 1

    for tipo in tipos_defensor:

        if tipo_golpe in tipos:
            multi *= tipos[tipo].get(tipo_golpe, 1)

    return multi


def calcular_dano(atacante, defensor, golpe):                  
    poder = golpes[golpe]['poder']
    categoria = golpes[golpe]['categoria']
    precisao = golpes[golpe]['precisao']
    evasao = defensor['evasao']
    tipo_golpe = golpes[golpe]['tipo']

    chance_acerto = precisao - evasao
    rolagem = r.randint(1, 100)
    mod = 0.85
    # mod vai veficar também stab e fraquezas e tudo é multiplicado ali 
    # ou seja é stab*tipagem*0.85 os dois só aparecem se forem vdd


    multiplicador = calcular_efetividade(tipo_golpe, defensor["tipagem"])

    if rolagem <= chance_acerto:
        if categoria == "fisico":
            dano = (((22*((atacante["ataque"] * poder) / defensor["defesa"]))/50)+2)*mod

        elif categoria == "especial":
            dano = (((22*((atacante["sp_ataque"] * poder) / defensor["sp_defesa"]))/50)+2)*mod

        else:
            dano = 0
    else:
         dano = 0
         print(f"{golpe} errou!!!")

    dano *= multiplicador

    return int(dano), multiplicador

def mostraEfetividade(multiplicador):
    if multiplicador == 0:
        print("Não teve efeito!")
    elif multiplicador >= 2:
        print("É super efetivo!")
    elif multiplicador < 1:
        print("Não é muito efetivo!")

modo_jogo = input("Quer jogar contra bot ou player? ")
modos_de_jogos = ['bot','player']

print(f"\nModo de jogo escolhido foi contra {modo_jogo}, boa sorte :)\n")

print("Pokemons disponiveis:\n")
for pokemons in poke:
    print("-", pokemons)

pokemon_user = input("\n Escolha seu pokemon: ")
if pokemon_user in poke:
    print(f"Você escolheu {pokemon_user}!")
else:
    print("Esse pokemon não está disponivel.")

player_1 = poke[pokemon_user].copy()

nome_pokemon = pokemon_user


if modo_jogo == "bot":

    pokemon_oponente = r.choice(list(poke.keys()))
    print(F"a escolha do adversario é {pokemon_oponente}")
    player_bot = poke[pokemon_oponente].copy()
    nome_pokemon_bot = pokemon_oponente

    print("\n A BATALHA VAI COMEÇAR!!!")

    while player_1["vida"] > 0 and player_bot["vida"] > 0:

        print(F"\n{nome_pokemon} - HP {player_1['vida']}")
        print(F"{nome_pokemon_bot} - HP {player_bot['vida']}")

        for move in player_1["moves"]:
            print(F"-", move)

        ataque = input("\nQual ataque você escolhe? ")
        if ataque in player_1['moves']:
            print(f"Player 1 escolheu {ataque}")

        else:
            print(f"\n {ataque}, não existe na tabela de golpes")
        
        if player_1["velocidade"] > player_bot["velocidade"]:
            dano, multiplicador = calcular_dano(player_1, player_bot, ataque)
            player_bot["vida"] -= dano

            print(f"\n{nome_pokemon} usou {ataque}")
            mostraEfetividade(multiplicador)
            print(f"{nome_pokemon} causou {dano} de dano")
            print(f"{nome_pokemon_bot} - HP {player_bot["vida"]}")

            if player_bot["vida"] > 0:
                    ataque_bot = r.choice(player_bot["moves"])
                    dano, multiplicador = calcular_dano(player_bot, player_1, ataque_bot)
                    player_1["vida"] -= dano

                    print(f"\n{nome_pokemon_bot} vai usar {ataque_bot}")
                    mostraEfetividade(multiplicador)
                    print(f"{nome_pokemon_bot} causou {dano} de dano")
                    print(f"{nome_pokemon} - HP {player_1["vida"]}")
            else:
                break
        else:
            ataque_bot = r.choice(player_bot["moves"])
            dano, multiplicador = calcular_dano(player_bot, player_1, ataque_bot)
            player_1["vida"] -= dano

            print(f"\n{nome_pokemon_bot} vai usar {ataque_bot}")
            mostraEfetividade(multiplicador)
            print(f"{nome_pokemon_bot} causou {dano} de dano")
            print(f"{nome_pokemon} - HP {player_1["vida"]}")
            
            if player_1["vida"] > 0:
                dano, multiplicador = calcular_dano(player_1, player_bot, ataque)
                player_bot["vida"] -= dano

                print(f"{nome_pokemon} causou {dano} de dano")
                print(f"{nome_pokemon_bot} - HP {player_bot["vida"]}")
            else:
                break
    if player_1["vida"] <= 0:
     print(f"\n{nome_pokemon} foi derrotado e {nome_pokemon_bot} venceu!!!")
    else:
     print(f"\n{nome_pokemon_bot} foi derrotado e {nome_pokemon} venceu!!!")

elif modo_jogo  == "player":
     
     print(f"\n Jogador 2 escolha seu pokemon.")

     print("Pokemons disponiveis:\n")
     for pokemons in poke:
        print("-", pokemons)

     pokemon_2 = input("\n Escolha seu pokemon: ")
     if pokemon_2 in poke:
        print(f"Você escolheu {pokemon_2}!")
     else:
        print("Esse pokemon não está disponivel.")

     player_2 = poke[pokemon_2].copy()

     nome_pokemon_2 = pokemon_2

     while player_1["vida"] > 0 and player_2["vida"] > 0:

        print(F"\n{nome_pokemon} - HP {player_1['vida']}")
        print(F"{nome_pokemon_2} - HP {player_2['vida']}")

        for move in player_1["moves"]:
            print(F"\n-", move)

        ataque_p1 = input("\nPlayer 1 - Qual ataque você escolhe? ")
        if ataque_p1 in player_1['moves']:
            print(f"Player 1 escolheu {ataque_p1}")

        else:
            print(f"\n {ataque_p1}, não existe na tabela de golpes")

        for move in player_2["moves"]:
            print(F"\n-", move)    

        ataque_p2 = input("\nPlayer 2 - Qual ataque você escolhe? ")
        if ataque_p2 in player_2["moves"]:
            print(f"Player 2 escolheu {ataque_p2}")
        else:
            print(f"\n {ataque_p2}, não existe na tabela de golpes")
        
        if player_1["velocidade"] > player_2["velocidade"]:
            dano, multiplicador = calcular_dano(player_1, player_2, ataque_p1)
            player_2["vida"] -= dano

            print(f"\n{nome_pokemon} usou {ataque_p1}")
            mostraEfetividade(multiplicador)
            print(f"{nome_pokemon} causou {dano} de dano")
            print(f"{nome_pokemon_2} - HP {player_2["vida"]}")

            if player_2["vida"] > 0:
                    dano, multiplicador = calcular_dano(player_2, player_1, ataque_p2)
                    player_1["vida"] -= dano

                    print(f"\n{nome_pokemon_2} vai usar {ataque_p2}")
                    mostraEfetividade(multiplicador)
                    print(f"{nome_pokemon_2} causou {dano} de dano")
                    print(f"{nome_pokemon} - HP {player_1["vida"]}")
            else:
                break
        else:
            dano, multiplicador = calcular_dano(player_2, player_1, ataque_p2)
            player_1["vida"] -= dano

            print(f"\n{nome_pokemon_2} vai usar {ataque_p2}")
            mostraEfetividade(multiplicador)
            print(f"{nome_pokemon_2} causou {dano} de dano")
            print(f"{nome_pokemon} - HP {player_1["vida"]}")
            
            if player_1["vida"] > 0:
                dano, multiplicador = calcular_dano(player_1, player_2, ataque_p1)
                player_2["vida"] -= dano

                print(f"{nome_pokemon} causou {dano} de dano")
                print(f"{nome_pokemon_2} - HP {player_2["vida"]}")
            else:
                break
     if player_1["vida"] <= 0:
      print(f"\n{nome_pokemon} foi derrotado e {nome_pokemon_2} venceu!!!")
     else:
      print(f"\n{nome_pokemon_2} foi derrotado e {nome_pokemon} venceu!!!")
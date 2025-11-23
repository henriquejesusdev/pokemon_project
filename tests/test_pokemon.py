from pokemon_project.pokemon import calcula_pontos_ataque, pokemon_evolui


# Testes da função calcula_pontos_ataque
def test_calcula_pontos_ataque_exemplo1():
    pokemon = {"forca_base": 10, "nivel": 1}
    assert calcula_pontos_ataque(pokemon) == 10


def test_calcula_pontos_ataque_exemplo2():
    pokemon = {"forca_base": 5, "nivel": 0}
    assert calcula_pontos_ataque(pokemon) == 0


def test_calcula_pontos_ataque_exemplo3():
    pokemon = {"forca_base": 20, "nivel": 5}
    assert calcula_pontos_ataque(pokemon) == 100


# Testes da função pokemon_evolui
def test_pokemon_evolui_exemplo1():
    pokemon = {"nivel": 15}
    assert pokemon_evolui(pokemon, 20) is False


def test_pokemon_evolui_exemplo2():
    pokemon = {"nivel": 20}
    assert pokemon_evolui(pokemon, 20) is True


def test_pokemon_evolui_exemplo3():
    pokemon = {"nivel": 25}
    assert pokemon_evolui(pokemon, 20) is True

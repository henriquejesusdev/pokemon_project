def calcula_pontos_ataque(pokemon: dict) -> int:
    forca_base = pokemon.get("forca_base", 0)
    nivel = pokemon.get("nivel", 0)
    
    if nivel == 0:
        return 0
    return forca_base * nivel


def pokemon_evolui(pokemon: dict, nivel_evolucao: int) -> bool:
    nivel_atual = pokemon.get("nivel", 0)
    return nivel_atual >= nivel_evolucao
Pokemon Project
===============

Pequeno projeto de exemplo com duas funções utilitárias para Pokémon:

- `calcula_pontos_ataque(pokemon: dict) -> int`: calcula pontos de ataque com base na força e nível.
- `pokemon_evolui(pokemon: dict, nivel_evolucao: int) -> bool`: verifica se um Pokémon evolui a partir do nível informado.

Requisitos
----------
- Python 3.14+
- Poetry 2.x

Instalação e ambiente
---------------------
```bash
python -m poetry install
```
O comando cria um virtualenv, instala o pacote local e o pytest (dependência de desenvolvimento).

Como rodar os testes
--------------------
```bash
python -m poetry run pytest -q
```

Exemplos rápidos
----------------
```python
from pokemon_project.pokemon import calcula_pontos_ataque, pokemon_evolui

pikachu = {"forca_base": 12, "nivel": 3}
print(calcula_pontos_ataque(pikachu))  # 36

print(pokemon_evolui({"nivel": 18}, 20))  # False
print(pokemon_evolui({"nivel": 25}, 20))  # True
```

Estrutura do projeto
--------------------
- `src/pokemon_project/pokemon.py`: funções principais.
- `tests/test_pokemon.py`: testes unitários com pytest.

Comandos úteis
--------------
- Ativar shell Poetry: `python -m poetry shell`
- Rodar pytest: `python -m poetry run pytest -q`

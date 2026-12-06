# RoboSim — simulador 2D de navegação robótica

RoboSim mostra um robô numa grade com paredes. O robô encontra uma rota com A*, segue a rota célula por célula e apresenta leituras simplificadas de sensores de distância nos quatro eixos. É uma simulação didática, não controla hardware real.

## Instalação e execução (Windows)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
robosim
```

## Controles
- Clique esquerdo numa célula livre: definir destino.
- Clique direito: adicionar/remover parede.
- Espaço: pausar/retomar.
- M: alternar movimento automático e manual.
- N: avançar um passo no modo manual.
- R: reiniciar mapa.
- Esc: fechar.

## Conceitos sem pressupor robótica

**Estado:** o robô precisa de posição (`x`, `y`) e caminho restante. `Robot` guarda isso.

**Mapa:** `Grid` sabe a largura, altura e quais células são obstáculos. `passable` responde se uma célula pode ser atravessada.

**Planejamento:** A* procura um caminho de custo baixo. Cada movimento custa 1 e a heurística Manhattan estima quantos passos faltam: `abs(x1-x2) + abs(y1-y2)`.

**Controle:** depois que existe uma rota, o robô executa o próximo passo. Uma versão mais realista receberia comandos de velocidade e corrigiria o movimento gradualmente.

**Sensor:** `axis_distances` mede células livres até um obstáculo ou limite do mapa, nos quatro eixos. É um sensor virtual simplificado.

## Fluxo de dados

O evento de clique escolhe um destino e chama `robot.plan(grid, goal)`. O planejador chama `find_path`, que devolve uma lista de coordenadas ou `None` se não há rota. A cada intervalo, `robot.step()` atualiza a posição. A interface redesenha o mapa e pergunta ao sensor as distâncias atuais.

## Arquivos

- `grid.py`: mapa, limites e vizinhos.
- `astar.py`: algoritmo de planejamento.
- `robot.py`: estado e execução do próximo passo.
- `sensors.py`: leituras virtuais.
- `app.py`: janela e controles.
- `tests/test_astar.py`: testes de caminhos e sensor.

## Testes

```powershell
pip install -e ".[dev]"
pytest
```

## Próximas melhorias

Adicione movimentos diagonais com custo correto; use Dijkstra para comparar algoritmos; crie sensor com campo de visão; mostre leituras no mapa; adicione velocidade, aceleração e colisões contínuas. Só depois considere simulação 3D com PyBullet ou outra ferramenta física.

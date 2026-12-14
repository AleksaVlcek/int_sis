# Intelligent Systems – Projects

Project assignments for the **Intelligent Systems** course at ETF Belgrade (2026/27). Both projects are Python/pygame simulations.

```bash
pip install pygame
```

## 1. Pysh It! (`materials1/`)

Search algorithms on a box-pushing puzzle. The agent moves up, down, left or right and pushes boxes (no pulling, one box at a time). The puzzle is solved when every box is on a goal tile. Each move costs 1.

Agents (`materials1/core/agents.py`): `DFS`, `BFS`, `AStar` (heuristic: sum of Manhattan distances from each box to its nearest goal), plus a random `Example` agent.

```bash
cd materials1
python main.py [map_file] [agent] [--headless]
```

- `map_file`: path to the map file (default `maps/map0.txt`)
- `agent`: `Example`, `DFS`, `BFS` or `AStar` (default `Example`)
- `--headless`: no GUI, results are printed to the terminal

Example: `python main.py maps/map1.txt AStar`

GUI controls: `SPACE` play/pause, `ENTER` jump to the final state, `R` go back to the start, `ESC` quit.

Map symbols: `#` wall, `-` floor, `A` agent, `B` box, `G` goal, `+` agent on a goal, `*` box on a goal.

## 2. SlipPy! (`materials2/`)

Game-tree search on an icy map. 2–4 players take turns collecting presents worth 1, 3 or 5 points. On each turn a player either steps one tile or slides in a direction until hitting an obstacle, the map edge or another player, collecting every present along the way. The game ends when all presents are collected, the round limit is reached, or every player passes in a row. The highest score wins.

Agents (`materials2/core/agents.py`), all with limited search depth:
- `MaxN`: any number of players; evaluation is the tuple of all scores
- `Minimax`, `MinimaxAlphaBeta`, `Negascout`: two players only; evaluation is the agent's score minus the opponent's
- `Random` and `Human`

```bash
cd materials2
python main.py [map_file] agent1 agent2 [agent3] [agent4] [--depth N] [--rounds N] [--headless] [--seed N]
```

- `map_file`: path to the map file (default `maps/map0.txt`)
- `agentN`: one agent per player on the map (default `Human` vs `Random`)
- `--depth`: search depth in individual turns (default 6)
- `--rounds`: maximum number of rounds (default 0, unlimited)
- `--headless`: no GUI; needs AI agents only and a positive `--rounds`
- `--seed`: random seed for `Random` agents

Example: `python main.py maps/map1.txt Minimax Random --rounds 20`

GUI controls: arrow keys slide, `SHIFT` + arrow steps one tile, `SPACE` pause/resume, `R` restart, `ESC` quit.

Map symbols: `#` obstacle, `-` floor, `A`–`D` players, `1` / `3` / `5` presents.

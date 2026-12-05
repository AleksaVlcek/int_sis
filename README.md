# Pysh It!

A Python/pygame simulation of search algorithms on a box-pushing puzzle, made for the **Intelligent Systems** course at ETF Belgrade (2026/27).

The agent moves up, down, left or right and pushes boxes (no pulling, one box at a time). The puzzle is solved when every box is on a goal tile. Each move costs 1.

Implemented agents (in `materials/core/agents.py`): `DFS`, `BFS`, `AStar` (heuristic: sum of Manhattan distances from each box to its nearest goal), plus a random `Example` agent.

## Running

```bash
pip install pygame
cd materials
python main.py [map_file] [agent] [--headless]
```

- `map_file`: path to the map file (default `maps/map0.txt`)
- `agent`: `Example`, `DFS`, `BFS` or `AStar` (default `Example`)
- `--headless`: no GUI, results are printed to the terminal

Example: `python main.py maps/map1.txt AStar`

GUI controls: `SPACE` play/pause, `ENTER` jump to the final state, `R` go back to the start, `ESC` quit.

## Maps

Maps are text files in `materials/maps/`: `#` wall, `-` floor, `A` agent, `B` box, `G` goal, `+` agent on a goal, `*` box on a goal.

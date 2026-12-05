from dataclasses import dataclass, field
from core.grid import Grid
from core.state import State
from core.path import Path
from collections import deque
import heapq
import random


@dataclass(slots=True)
class SearchStats:
    generated: int = 0  # initial state + all returned successors, including duplicates
    expanded: int = 0   # states whose successors were requested
    max_frontier: int = 0


@dataclass(slots=True)
class Agent:
    name: str
    stats: SearchStats = field(default_factory=SearchStats, init=False)

    def find_path(self, grid: Grid, start: State) -> Path | None:
        raise NotImplementedError


class ExampleAgent(Agent):
    def __init__(self):
        super().__init__('Example')

    def find_path(self, grid: Grid, start: State) -> Path | None:
        self.stats = SearchStats(generated=1, max_frontier=1)

        current = start
        nodes = [start]

        for _ in range(1000):
            if grid.is_goal(current):
                return Path(nodes)

            successors = grid.get_successors(current)

            self.stats.expanded += 1
            self.stats.generated += len(successors)

            if not successors:
                return None

            current = random.choice(successors)
            nodes.append(current)

        if grid.is_goal(current):
            return Path(nodes)

        return None


def reconstruct_path(path_map: dict[State, State | None], goal: State) -> Path:
    nodes = []
    current = goal
    while current is not None:
        nodes.append(current)
        current = path_map[current]
    nodes.reverse()
    return Path(nodes)


def heuristic(grid, state, goals):
    total = 0
    for box in grid.get_positions(state.boxes):
        nearest = None
        for goal in goals:
            d = grid.manhattan(box, goal)
            if nearest is None or d < nearest:
                nearest = d
        total += nearest
    return total


class DFSAgent(Agent):
    def __init__(self):
        super().__init__('DFS')

    def find_path(self, grid: Grid, start: State) -> Path | None:
        self.stats = SearchStats(generated=1, max_frontier=1)

        struct: list[tuple[State, State | None]] = [(start, None)]
        visited: set[State] = set()
        path_map: dict[State, State | None] = {start: None}

        if grid.is_goal(start):
            return Path([start])

        while struct:
            state, p = struct.pop()

            if state in visited:
                continue
            visited.add(state)
            path_map[state] = p

            successors = grid.get_successors(state)
            self.stats.expanded += 1
            self.stats.generated += len(successors)

            for child in successors:
                if grid.is_goal(child):
                    path_map[child] = state
                    return reconstruct_path(path_map, child)

            for child in reversed(successors):
                if child not in visited:
                    struct.append((child, state))

            self.stats.max_frontier = max(self.stats.max_frontier, len(struct))

        return None


class BFSAgent(Agent):
    def __init__(self):
        super().__init__('BFS')

    def find_path(self, grid: Grid, start: State) -> Path | None:
        self.stats = SearchStats(generated = 1, max_frontier = 1)

        struct: deque[tuple[State, State | None]] = deque([(start, None)])
        visited: set[State] = set()
        path_map: dict[State, State | None] = {start: None}

        if grid.is_goal(start):
            return Path([start])

        while (struct):
            state, p = struct.popleft()

            if state in visited:
                continue
            visited.add(state)
            path_map[state] = p

            successors = grid.get_successors(state)
            self.stats.expanded += 1
            self.stats.generated += len(successors)

            for child in successors:
                if grid.is_goal(child):
                    path_map[child] = state
                    return reconstruct_path(path_map, child)
                if child not in visited:
                    struct.append((child, state))

            self.stats.max_frontier = max(self.stats.max_frontier, len(struct))
        
        return None


class AStar(Agent):
    def __init__(self):
        super().__init__('AStar')

    def find_path(self, grid: Grid, start: State) -> Path | None:
        self.stats = SearchStats(generated=1, max_frontier=1)

        goal_positions = list(grid.get_positions(grid.goals))

        counter = 0
        struct = [(heuristic(grid, start, goal_positions), counter, 0, start, None)]
        visited: set[State] = set()
        path_map: dict[State, State | None] = {}

        while struct:
            score, _, w, state, p = heapq.heappop(struct)

            if state in visited:
                continue
            visited.add(state)
            path_map[state] = p

            if grid.is_goal(state):
                return reconstruct_path(path_map, state)

            successors = grid.get_successors(state)
            self.stats.expanded += 1
            self.stats.generated += len(successors)

            for child in successors:
                if child not in visited:
                    counter += 1
                    heapq.heappush(struct, (w + 1 + heuristic(grid, child, goal_positions), counter, w + 1, child, state))

            self.stats.max_frontier = max(self.stats.max_frontier, len(struct))

        return None


AGENTS = {'Example': ExampleAgent, 'DFS': DFSAgent, 'BFS': BFSAgent, 'AStar': AStar}


def create_agent(name: str) -> Agent:
    if name not in AGENTS:
        raise ValueError(f'Unknown agent {name!r}. Available: {", ".join(AGENTS)}')
    return AGENTS[name]()

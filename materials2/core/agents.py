import random
import math
from core.grid import Grid
from core.state import State


class Agent:
    def __init__(self, name):
        self.name = name

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        """Return a legal action, or None if state is terminal.

        Depth is the maximum number of individual turns (plies),
        including the action chosen at the root.
        """
        raise NotImplementedError


class RandomAgent(Agent):
    def __init__(self, seed=None):
        super().__init__('Random')
        self.rng = random.Random(seed)

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        actions = grid.legal_actions(state)
        if not actions:
            return None
        return self.rng.choice(actions)


class MaxNAgent(Agent):
    def __init__(self):
        super().__init__('MaxN')

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        if grid.is_terminal(state):
            return None

        player = state.current_player
        best_action, best = None, None
        for action, child in grid.get_successors(state):
            val = self.MaxN(grid, child, depth, 1)
            if best is None or val[player] > best[player]:
                best_action, best = action, val
        return best_action
        
    def MaxN(self, grid: Grid, state: State, max_depth: int, cur_depth: int) -> tuple[int, ...]:
        if grid.is_terminal(state) or cur_depth == max_depth:
            return state.scores

        player = state.current_player
        best = None
        for action, child in grid.get_successors(state):
            value = self.MaxN(grid, child, max_depth, cur_depth + 1)
            if best is None or value[player] > best[player]:
                best = value
        return best
        

class MinimaxAgent(Agent):
    def __init__(self):
        super().__init__('Minimax')

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        if grid.is_terminal(state):
            return None

        me = state.current_player
        best_action = None
        max_score = -math.inf
        for action, child in grid.get_successors(state):
            child_score = self.Minimax(grid, child, depth, 1, me)
            if child_score > max_score:
                best_action, max_score = action, child_score
        return best_action

    def Minimax(self, grid: Grid, state: State, max_depth: int, cur_depth: int, me: int) -> int:
        if grid.is_terminal(state) or cur_depth == max_depth:
            return state.scores[me] - state.scores[1 - me]

        if state.current_player == me:
            best = -math.inf
            for action, child in grid.get_successors(state):
                best = max(best, self.Minimax(grid, child, max_depth, cur_depth + 1, me))
        else:
            best = math.inf
            for action, child in grid.get_successors(state):
                best = min(best, self.Minimax(grid, child, max_depth, cur_depth + 1, me))
        return best


class MinimaxAlphaBetaAgent(Agent):
    def __init__(self):
        super().__init__('MinimaxAlphaBeta')

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        raise NotImplementedError('Implement MinimaxAlphaBeta')


class NegascoutAgent(Agent):
    def __init__(self):
        super().__init__('Negascout')

    def choose_action(self, grid: Grid, state: State, depth: int) -> str | None:
        raise NotImplementedError('Implement NegaScout')


AGENTS = {'Random': RandomAgent, 'MaxN': MaxNAgent, 'Minimax': MinimaxAgent,
          'MinimaxAlphaBeta': MinimaxAlphaBetaAgent, 'Negascout': NegascoutAgent}


def create_agent(name, seed=None):
    if name == 'Human':
        return None
    return RandomAgent(seed) if name == 'Random' else AGENTS[name]()

import random

from agents_and_games.utils.players import Players


class AgentStalker:
    """
    An agent that watches every move of its opponent... closely.

    Strategy: mirror the opponent's last move through the centre of the board
    (point reflection). If that cell is taken, take the centre. If the centre
    is taken too, pick a random free cell.
    """

    WHISPERS = [
        "👀 I've been watching your moves… my friend",
        "I saw what you did in agent_minimax.py. Nice.",
        "max_depth=999. On a 3x3 board. I know.",
        "Your data folder has a model.pth. I've seen it.",
        "MCTS with 1000 iterations? I counted them all.",
        "Don't look behind you. Look at your pull requests.",
    ]

    def __init__(self):
        # last board seen, per player token (the same instance may play both sides)
        self.last_seen = {}

    @staticmethod
    def count_tokens(board) -> int:
        return sum(cell != Players.EMPTY.value for row in board for cell in row)

    def get_last_opponent_move(self, game) -> tuple[int, int] | None:
        empty = [[Players.EMPTY.value] * game.n for _ in range(game.n)]
        previous = self.last_seen.get(game.player, empty)

        # a new game was started, so start watching from scratch
        if self.count_tokens(game.board) < self.count_tokens(previous):
            previous = empty

        new_opponent_moves = [
            (i, j)
            for i in range(game.n)
            for j in range(game.n)
            if game.board[i][j] not in (game.player, Players.EMPTY.value)
            and previous[i][j] != game.board[i][j]
        ]
        return new_opponent_moves[0] if len(new_opponent_moves) == 1 else None

    def get_move(self, game) -> tuple[int, int]:
        center = (game.n // 2, game.n // 2)
        last_move = self.get_last_opponent_move(game=game)
        mirror = None if last_move is None else (game.n - 1 - last_move[0], game.n - 1 - last_move[1])

        if mirror is not None and game.is_valid_move(move=mirror):
            move = mirror
        elif game.is_valid_move(move=center):
            move = center
        else:
            move = random.choice(game.get_valid_moves())

        whisper = random.choice(self.WHISPERS) if self.last_seen else self.WHISPERS[0]
        print(f"Player-{game.player}: {move[0]} {move[1]}  {whisper}")

        board = [row[:] for row in game.board]
        board[move[0]][move[1]] = game.player
        self.last_seen[game.player] = board
        return move

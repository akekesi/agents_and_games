import unittest
from unittest.mock import patch
from agents_and_games.utils.players import Players
from agents_and_games.games.tic_tac_toe import TicTacToe
from agents_and_games.agents.agent_stalker import AgentStalker


class TestAgentStalker(unittest.TestCase):

    def setUp(self):
        self.tic_tac_toe = TicTacToe()
        self.agent_stalker = AgentStalker()

    def tearDown(self):
        del self.tic_tac_toe
        del self.agent_stalker

    @patch("builtins.print")
    def test_get_move_first_takes_center(self, mock_print):
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (1, 1))
        self.assertIn("I've been watching your moves… my friend", mock_print.call_args[0][0])

    @patch("builtins.print")
    def test_get_move_mirrors_opponent(self, mock_print):
        self.tic_tac_toe.make_move(move=(0, 0))
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (2, 2))

        self.tic_tac_toe.make_move(move=(2, 2))
        self.tic_tac_toe.make_move(move=(0, 1))
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (2, 1))

    @patch("builtins.print")
    def test_get_move_mirror_taken_takes_center(self, mock_print):
        self.tic_tac_toe.board[2][2] = Players.P2.value
        self.tic_tac_toe.board[0][0] = Players.P1.value
        self.tic_tac_toe.init_player(player=Players.P2.value)
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (1, 1))

    @patch("builtins.print")
    def test_get_move_mirror_and_center_taken_random(self, mock_print):
        self.tic_tac_toe.make_move(move=(1, 1))
        move = self.agent_stalker.get_move(game=self.tic_tac_toe)
        self.assertIn(move, self.tic_tac_toe.get_valid_moves())

    @patch("builtins.print")
    def test_get_move_new_game(self, mock_print):
        self.tic_tac_toe.make_move(move=(0, 2))
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (2, 0))

        self.tic_tac_toe.init_board()
        self.tic_tac_toe.init_player()
        self.tic_tac_toe.make_move(move=(1, 0))
        self.assertEqual(self.agent_stalker.get_move(game=self.tic_tac_toe), (1, 2))

    @patch("builtins.print")
    def test_play_game_always_valid(self, mock_print):
        for _ in range(50):
            self.tic_tac_toe.init_board()
            self.tic_tac_toe.init_player()
            self.tic_tac_toe.play_game(player_1=AgentStalker(), player_2=AgentStalker())
            self.assertTrue(self.tic_tac_toe.is_game_over())

    @patch("builtins.print")
    def test_same_instance_plays_both_sides(self, mock_print):
        self.tic_tac_toe.play_game(player_1=self.agent_stalker, player_2=self.agent_stalker)
        self.assertTrue(self.tic_tac_toe.is_game_over())
        self.assertIn(Players.P1.value, self.agent_stalker.last_seen)
        self.assertIn(Players.P2.value, self.agent_stalker.last_seen)


if __name__ == "__main__":
    unittest.main()

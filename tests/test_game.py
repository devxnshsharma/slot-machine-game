"""Unit tests for the slot machine game."""

import unittest
from unittest.mock import Mock, patch, MagicMock
from src.game import GameEngine
from src.config.settings import GameConfig
from src.utils.validators import InputValidator
from src.utils.exceptions import (
    ValidationError,
    InsufficientFundsError,
    InvalidBetError,
)


class TestGameEngine(unittest.TestCase):
    """Test cases for GameEngine."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.config = GameConfig()
        self.engine = GameEngine(self.config)
    
    def test_initial_balance(self):
        """Test initial balance is set correctly."""
        self.assertEqual(self.engine.get_balance(), self.config.INITIAL_BALANCE)
    
    def test_validate_bet_valid(self):
        """Test validation of valid bet."""
        valid_bet = 50
        result = self.engine.validate_bet(valid_bet)
        self.assertEqual(result, valid_bet)
    
    def test_validate_bet_string(self):
        """Test validation of bet as string."""
        result = self.engine.validate_bet("50")
        self.assertEqual(result, 50)
    
    def test_validate_bet_insufficient_funds(self):
        """Test validation fails with insufficient funds."""
        self.engine.balance = 10
        with self.assertRaises(InsufficientFundsError):
            self.engine.validate_bet(50)
    
    def test_validate_bet_out_of_range(self):
        """Test validation fails with out of range bet."""
        with self.assertRaises(ValidationError):
            self.engine.validate_bet(self.config.MAX_BET + 1)
    
    def test_validate_bet_negative(self):
        """Test validation fails with negative bet."""
        with self.assertRaises(ValidationError):
            self.engine.validate_bet(-10)
    
    def test_validate_bet_zero(self):
        """Test validation fails with zero bet."""
        with self.assertRaises(ValidationError):
            self.engine.validate_bet(0)
    
    def test_spin_logic_returns_three_symbols(self):
        """Test spin logic returns 3 symbols."""
        result = self.engine._spin_logic()
        self.assertEqual(len(result), 3)
        for symbol in result:
            self.assertIn(symbol, self.config.SYMBOLS)
    
    def test_spin_deducts_bet(self):
        """Test spin deducts bet from balance."""
        initial_balance = self.engine.get_balance()
        bet = 10
        self.engine.spin(bet)
        self.assertLess(self.engine.get_balance(), initial_balance)
    
    def test_spin_increments_spin_counter(self):
        """Test spin increments total spins counter."""
        initial_spins = self.engine.total_spins
        self.engine.spin(10)
        self.assertEqual(self.engine.total_spins, initial_spins + 1)
    
    def test_balance_cannot_go_negative(self):
        """Test balance never goes below zero."""
        self.engine.balance = 5
        try:
            self.engine.spin(10)
        except InsufficientFundsError:
            pass
        self.assertGreaterEqual(self.engine.get_balance(), 0)
    
    def test_get_stats(self):
        """Test stats retrieval."""
        stats = self.engine.get_stats()
        self.assertIn("balance", stats)
        self.assertIn("total_spins", stats)
        self.assertIn("total_winnings", stats)
        self.assertIn("total_losses", stats)
    
    def test_reset_game(self):
        """Test game reset."""
        self.engine.spin(10)
        self.engine.reset()
        self.assertEqual(self.engine.get_balance(), self.config.INITIAL_BALANCE)
        self.assertEqual(self.engine.total_spins, 0)


class TestInputValidator(unittest.TestCase):
    """Test cases for InputValidator."""
    
    def test_validate_bet_valid_int(self):
        """Test valid integer bet."""
        result = InputValidator.validate_bet(50, 1, 1000)
        self.assertEqual(result, 50)
    
    def test_validate_bet_valid_string(self):
        """Test valid string bet."""
        result = InputValidator.validate_bet("50", 1, 1000)
        self.assertEqual(result, 50)
    
    def test_validate_bet_invalid_string(self):
        """Test invalid string bet."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_bet("abc", 1, 1000)
    
    def test_validate_bet_empty_string(self):
        """Test empty string bet."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_bet("", 1, 1000)
    
    def test_validate_bet_below_min(self):
        """Test bet below minimum."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_bet(0, 1, 1000)
    
    def test_validate_bet_above_max(self):
        """Test bet above maximum."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_bet(1001, 1, 1000)
    
    def test_validate_balance_positive(self):
        """Test positive balance."""
        result = InputValidator.validate_balance(100)
        self.assertEqual(result, 100)
    
    def test_validate_balance_negative(self):
        """Test negative balance."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_balance(-10)
    
    def test_validate_balance_float(self):
        """Test float balance."""
        result = InputValidator.validate_balance(100.0)
        self.assertEqual(result, 100)
    
    def test_validate_balance_float_not_whole(self):
        """Test non-whole float balance."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_balance(100.5)
    
    def test_validate_symbol_valid(self):
        """Test valid symbol."""
        symbols = ['🍒', '🍉', '🍋']
        result = InputValidator.validate_symbol('🍒', symbols)
        self.assertEqual(result, '🍒')
    
    def test_validate_symbol_invalid(self):
        """Test invalid symbol."""
        symbols = ['🍒', '🍉', '🍋']
        with self.assertRaises(ValidationError):
            InputValidator.validate_symbol('🎰', symbols)
    
    def test_validate_filename_valid(self):
        """Test valid filename."""
        result = InputValidator.validate_filename("game_state.json")
        self.assertEqual(result, "game_state.json")
    
    def test_validate_filename_path_traversal(self):
        """Test path traversal attack prevention."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_filename("../../../etc/passwd")
    
    def test_validate_filename_invalid_chars(self):
        """Test invalid characters in filename."""
        with self.assertRaises(ValidationError):
            InputValidator.validate_filename("file<>name.txt")


class TestGameConfig(unittest.TestCase):
    """Test cases for GameConfig."""
    
    def test_config_initialization(self):
        """Test config initializes with defaults."""
        config = GameConfig()
        self.assertIsNotNone(config.SYMBOLS)
        self.assertIsNotNone(config.PAYOUTS)
        self.assertIsNotNone(config.DATA_DIR)
    
    def test_get_payout_multiplier_valid(self):
        """Test get payout for valid symbol."""
        config = GameConfig()
        multiplier = config.get_payout_multiplier('🍒')
        self.assertEqual(multiplier, 2.0)
    
    def test_get_payout_multiplier_invalid(self):
        """Test get payout for invalid symbol."""
        config = GameConfig()
        with self.assertRaises(ValueError):
            config.get_payout_multiplier('🎰')


def run_tests(verbosity: int = 2) -> int:
    """Run all tests.
    
    Args:
        verbosity: Test output verbosity level.
        
    Returns:
        Exit code (0 for success, 1 for failure).
    """
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestGameEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestInputValidator))
    suite.addTests(loader.loadTestsFromTestCase(TestGameConfig))
    
    runner = unittest.TextTestRunner(verbosity=verbosity)
    result = runner.run(suite)
    
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    import sys
    sys.exit(run_tests())

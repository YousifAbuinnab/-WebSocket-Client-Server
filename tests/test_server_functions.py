"""
Unit tests for the WebSocket calculator server functions.
"""

import pytest
from src.server import add_numbers


class TestCalculatorFunctions:
    """Test cases for calculator functions."""
    
    def test_add_numbers_integers(self):
        """Test addition with integers."""
        assert add_numbers(5, 3) == 8
        assert add_numbers(-2, 7) == 5
        assert add_numbers(0, 0) == 0
        assert add_numbers(-5, -3) == -8
    
    def test_add_numbers_floats(self):
        """Test addition with floats."""
        assert add_numbers(2.5, 3.7) == 6.2
        assert add_numbers(-1.5, 2.0) == 0.5
        assert add_numbers(0.1, 0.2) == pytest.approx(0.3, rel=1e-9)
    
    def test_add_numbers_mixed(self):
        """Test addition with mixed int and float."""
        assert add_numbers(5, 2.5) == 7.5
        assert add_numbers(3.2, 7) == 10.2
    
    def test_add_numbers_type_error(self):
        """Test addition with invalid types."""
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            add_numbers("5", 3)
        
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            add_numbers(5, "3")
        
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            add_numbers(None, 5)
    



class TestEdgeCases:
    """Test edge cases for calculator functions."""
    
    def test_large_numbers(self):
        """Test with large numbers."""
        large_num = 1e10
        assert add_numbers(large_num, large_num) == 2e10
    
    def test_very_small_numbers(self):
        """Test with very small numbers."""
        small_num = 1e-10
        assert add_numbers(small_num, small_num) == 2e-10
    
    def test_infinity(self):
        """Test with infinity values."""
        inf = float('inf')
        assert add_numbers(inf, 1) == inf
    
    def test_zero_operations(self):
        """Test operations with zero."""
        assert add_numbers(0, 0) == 0
        assert add_numbers(5, 0) == 5
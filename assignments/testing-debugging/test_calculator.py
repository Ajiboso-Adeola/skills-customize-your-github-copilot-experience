"""
Unit tests for the calculator module using pytest
Students will complete these tests
"""

import pytest
from calculator import add, subtract, multiply, divide, power, square_root


class TestBasicOperations:
    """Test basic arithmetic operations"""
    
    def test_add_positive_numbers(self):
        """Test adding two positive numbers"""
        # TODO: Write assertion for add(2, 3) == 5
        pass
    
    def test_add_negative_numbers(self):
        """Test adding negative numbers"""
        # TODO: Write assertion for add(-2, -3) == -5
        pass
    
    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers"""
        # TODO: Write assertion for subtract(10, 3) == 7
        pass
    
    def test_multiply_numbers(self):
        """Test multiplying numbers"""
        # TODO: Write assertion for multiply(4, 5) == 20
        pass


class TestDivision:
    """Test division operations and error handling"""
    
    def test_divide_positive_numbers(self):
        """Test dividing positive numbers"""
        # TODO: Write assertion for divide(10, 2) == 5
        pass
    
    def test_divide_by_zero_raises_error(self):
        """Test that dividing by zero raises ValueError"""
        # TODO: Use pytest.raises(ValueError) to verify divide(10, 0) raises an error
        pass


class TestEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_operations_with_zero(self):
        """Test operations involving zero"""
        # TODO: Write assertions for operations with 0
        pass
    
    def test_power_operation(self):
        """Test power/exponentiation"""
        # TODO: Write assertion for power(2, 3) == 8
        pass
    
    def test_square_root(self):
        """Test square root operation"""
        # TODO: Write assertion for square_root(16) == 4
        pass
    
    def test_square_root_negative_raises_error(self):
        """Test that square root of negative raises ValueError"""
        # TODO: Use pytest.raises(ValueError) to verify square_root(-1) raises an error
        pass


# Run tests with: pytest test_calculator.py -v

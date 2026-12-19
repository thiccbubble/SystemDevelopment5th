"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_range_error(self):
        """Test adding numbers outside valid range."""
        # Arrange
        calc = Calculator()
        a = 1e10  # Assuming this is outside valid range
        b = 5

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected
    
    def test_range_error(self):
        """Test subtracting numbers outside valid range."""
        # Arrange
        calc = Calculator()
        a = 1e10  # Assuming this is outside valid range
        b = 5

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_range_error(self):
        """Test multiplying numbers outside valid range."""
        # Arrange
        calc = Calculator()
        a = 1e10  # Assuming this is outside valid range
        b = 5

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero(self):
        """Test dividing by zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0

        # Act & Assert
        with pytest.raises(ValueError):
            calc.divide(a, b)

    def test_range_error(self):
        """Test dividing numbers outside valid range."""
        # Arrange
        calc = Calculator()
        a = 1e10  # Assuming this is outside valid range
        b = 5

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)


class TestSecondOperandValidation:
    """Kill mutants that drop `b` from validate_input(a, b)."""

    @pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
    def test_second_operand_out_of_range(self, method):
        # Arrange
        calc = Calculator()
        a = 5
        b = 1e10

        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, method)(a, b)


class TestErrorMessages:
    """Kill mutants that change exception messages."""

    def test_divide_by_zero_message(self):
        # Arrange
        calc = Calculator()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calc.divide(5, 0)

        # Assert
        assert str(exc_info.value) == "Cannot divide by zero"

    def test_invalid_input_message(self):
        # Arrange
        calc = Calculator()

        # Act
        with pytest.raises(InvalidInputException) as exc_info:
            calc.add(1e10, 5)

        # Assert
        assert str(exc_info.value) == "Input value is outside the valid range"


class TestBoundaries:
    """Kill mutants that turn <= into < in validate_input."""

    def test_max_value_is_accepted(self):
        # Arrange
        calc = Calculator()
        a = Calculator.MAX_VALUE
        b = 0

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == Calculator.MAX_VALUE

    def test_min_value_is_accepted(self):
        # Arrange
        calc = Calculator()
        a = Calculator.MIN_VALUE
        b = 0

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == Calculator.MIN_VALUE

    @pytest.mark.parametrize("value", [Calculator.MAX_VALUE + 1, Calculator.MIN_VALUE - 1])
    def test_just_outside_range_is_rejected(self, value):
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(value, 0)
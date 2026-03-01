"""Unit tests for the programmer calculator."""

import unittest
from calculator import Calculator, format_result


class TestCalculator(unittest.TestCase):
    """Test cases for the Calculator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.calc = Calculator()
    
    # Number parsing tests
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(self.calc.parse_number("42"), 42)
        self.assertEqual(self.calc.parse_number("100"), 100)
        self.assertEqual(self.calc.parse_number(42), 42)
    
    def test_parse_hex(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(self.calc.parse_number("0x10"), 16)
        self.assertEqual(self.calc.parse_number("0xFF"), 255)
        self.assertEqual(self.calc.parse_number("0xAB"), 171)
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(self.calc.parse_number("0b1010"), 10)
        self.assertEqual(self.calc.parse_number("0b11111111"), 255)
        self.assertEqual(self.calc.parse_number("0b1"), 1)
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(self.calc.parse_number("0o10"), 8)
        self.assertEqual(self.calc.parse_number("0o77"), 63)
        self.assertEqual(self.calc.parse_number("0o755"), 493)
    
    def test_parse_invalid(self):
        """Test parsing invalid numbers."""
        with self.assertRaises(ValueError):
            self.calc.parse_number("not a number")
        with self.assertRaises(ValueError):
            self.calc.parse_number([])
    
    # Arithmetic operation tests
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(self.calc.add("10", "20"), 30)
        self.assertEqual(self.calc.add(5, 7), 12)
    
    def test_add_hex(self):
        """Test addition with hexadecimal numbers."""
        self.assertEqual(self.calc.add("0x10", "0x20"), 48)
        self.assertEqual(self.calc.add("0xFF", "0x01"), 256)
    
    def test_add_binary(self):
        """Test addition with binary numbers."""
        self.assertEqual(self.calc.add("0b1010", "0b0101"), 15)
        self.assertEqual(self.calc.add("0b1111", "0b0001"), 16)
    
    def test_add_mixed_bases(self):
        """Test addition with mixed number bases."""
        self.assertEqual(self.calc.add("0x10", "0b1010"), 26)
        self.assertEqual(self.calc.add("10", "0o10"), 18)
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(self.calc.sub("20", "10"), 10)
        self.assertEqual(self.calc.sub(100, 42), 58)
    
    def test_sub_hex(self):
        """Test subtraction with hexadecimal numbers."""
        self.assertEqual(self.calc.sub("0x20", "0x10"), 16)
        self.assertEqual(self.calc.sub("0xFF", "0x0F"), 240)
    
    def test_sub_negative_result(self):
        """Test subtraction resulting in negative numbers."""
        self.assertEqual(self.calc.sub("10", "20"), -10)
        self.assertEqual(self.calc.sub("0x10", "0x20"), -16)
    
    # Bitwise operation tests
    def test_and_basic(self):
        """Test bitwise AND operation."""
        self.assertEqual(self.calc.and_("0xFF", "0xAA"), 0xAA)
        self.assertEqual(self.calc.and_("0b1111", "0b1010"), 0b1010)
        self.assertEqual(self.calc.and_(15, 7), 7)
    
    def test_and_zero(self):
        """Test bitwise AND with zero."""
        self.assertEqual(self.calc.and_("0xFF", "0x00"), 0)
        self.assertEqual(self.calc.and_("0b1111", "0b0000"), 0)
    
    def test_or_basic(self):
        """Test bitwise OR operation."""
        self.assertEqual(self.calc.or_("0xF0", "0x0F"), 0xFF)
        self.assertEqual(self.calc.or_("0b1100", "0b0011"), 0b1111)
        self.assertEqual(self.calc.or_(8, 4), 12)
    
    def test_or_zero(self):
        """Test bitwise OR with zero."""
        self.assertEqual(self.calc.or_("0xFF", "0x00"), 0xFF)
        self.assertEqual(self.calc.or_(42, 0), 42)
    
    def test_xor_basic(self):
        """Test bitwise XOR operation."""
        self.assertEqual(self.calc.xor("0xFF", "0xAA"), 0x55)
        self.assertEqual(self.calc.xor("0b1100", "0b1010"), 0b0110)
        self.assertEqual(self.calc.xor(15, 7), 8)
    
    def test_xor_same_value(self):
        """Test XOR of identical values (should be zero)."""
        self.assertEqual(self.calc.xor("0xFF", "0xFF"), 0)
        self.assertEqual(self.calc.xor(42, 42), 0)
    
    def test_not_basic(self):
        """Test bitwise NOT operation."""
        # NOT with 8 bits
        self.assertEqual(self.calc.not_("0xFF", bits=8), 0x00)
        self.assertEqual(self.calc.not_("0x00", bits=8), 0xFF)
        self.assertEqual(self.calc.not_("0b10101010", bits=8), 0b01010101)
    
    def test_not_32bit(self):
        """Test bitwise NOT with 32-bit default."""
        self.assertEqual(self.calc.not_("0x00000000", bits=32), 0xFFFFFFFF)
        self.assertEqual(self.calc.not_("0xFFFFFFFF", bits=32), 0x00000000)
    
    def test_not_custom_bits(self):
        """Test bitwise NOT with custom bit width."""
        self.assertEqual(self.calc.not_("0b1111", bits=4), 0b0000)
        self.assertEqual(self.calc.not_("0b0000", bits=4), 0b1111)
        self.assertEqual(self.calc.not_(15, bits=16), 0xFFF0)
    
    def test_shl_basic(self):
        """Test shift left operation."""
        self.assertEqual(self.calc.shl("0b0001", "2"), 0b0100)
        self.assertEqual(self.calc.shl("1", "3"), 8)
        self.assertEqual(self.calc.shl("0x01", "4"), 0x10)
    
    def test_shl_zero(self):
        """Test shift left by zero."""
        self.assertEqual(self.calc.shl("42", "0"), 42)
        self.assertEqual(self.calc.shl("0xFF", 0), 0xFF)
    
    def test_shl_large(self):
        """Test shift left by large amount."""
        self.assertEqual(self.calc.shl("1", "8"), 256)
        self.assertEqual(self.calc.shl("0x01", "16"), 0x10000)
    
    def test_shr_basic(self):
        """Test shift right operation."""
        self.assertEqual(self.calc.shr("0b1000", "2"), 0b0010)
        self.assertEqual(self.calc.shr("8", "3"), 1)
        self.assertEqual(self.calc.shr("0x10", "4"), 0x01)
    
    def test_shr_zero(self):
        """Test shift right by zero."""
        self.assertEqual(self.calc.shr("42", "0"), 42)
        self.assertEqual(self.calc.shr("0xFF", 0), 0xFF)
    
    def test_shr_to_zero(self):
        """Test shift right until zero."""
        self.assertEqual(self.calc.shr("0b1111", "4"), 0)
        self.assertEqual(self.calc.shr("15", "10"), 0)


class TestFormatResult(unittest.TestCase):
    """Test cases for the format_result function."""
    
    def test_format_all(self):
        """Test formatting with all bases."""
        result = format_result(255, show_all=True)
        self.assertIn("0xff", result.lower())
        self.assertIn("0b11111111", result.lower())
        self.assertIn("0o377", result.lower())
        self.assertIn("255", result)
    
    def test_format_decimal_only(self):
        """Test formatting with decimal only."""
        result = format_result(42, show_all=False)
        self.assertEqual(result, "42")
        self.assertNotIn("0x", result)


if __name__ == "__main__":
    unittest.main()

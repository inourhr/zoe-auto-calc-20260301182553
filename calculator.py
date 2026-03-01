"""Programmer calculator supporting hex/bin/oct/dec parsing and bitwise operations."""


class Calculator:
    """A programmer calculator that handles different number bases and bitwise operations."""
    
    @staticmethod
    def parse_number(value):
        """
        Parse a number from string supporting hex (0x), binary (0b), octal (0o), and decimal.
        
        Args:
            value: String or int representing the number
            
        Returns:
            int: Parsed integer value
            
        Raises:
            ValueError: If the input cannot be parsed
        """
        if isinstance(value, int):
            return value
        
        if not isinstance(value, str):
            raise ValueError(f"Expected string or int, got {type(value)}")
        
        value = value.strip()
        
        # Python's int() function handles 0x, 0b, 0o prefixes with base=0
        try:
            return int(value, 0)
        except ValueError:
            raise ValueError(f"Cannot parse '{value}' as a number")
    
    def add(self, a, b):
        """Add two numbers."""
        return self.parse_number(a) + self.parse_number(b)
    
    def sub(self, a, b):
        """Subtract b from a."""
        return self.parse_number(a) - self.parse_number(b)
    
    def and_(self, a, b):
        """Bitwise AND of two numbers."""
        return self.parse_number(a) & self.parse_number(b)
    
    def or_(self, a, b):
        """Bitwise OR of two numbers."""
        return self.parse_number(a) | self.parse_number(b)
    
    def xor(self, a, b):
        """Bitwise XOR of two numbers."""
        return self.parse_number(a) ^ self.parse_number(b)
    
    def not_(self, a, bits=32):
        """
        Bitwise NOT of a number.
        
        Args:
            a: Number to invert
            bits: Number of bits to consider (default 32)
            
        Returns:
            int: Bitwise NOT result
        """
        value = self.parse_number(a)
        # Create mask for the specified number of bits
        mask = (1 << bits) - 1
        return ~value & mask
    
    def shl(self, a, shift):
        """Shift a left by shift bits."""
        return self.parse_number(a) << self.parse_number(shift)
    
    def shr(self, a, shift):
        """Shift a right by shift bits (logical shift)."""
        return self.parse_number(a) >> self.parse_number(shift)


def format_result(value, show_all=True):
    """
    Format a result in multiple bases.
    
    Args:
        value: Integer value to format
        show_all: If True, show all formats; if False, just decimal
        
    Returns:
        str: Formatted string with hex, bin, oct, and dec representations
    """
    if not show_all:
        return str(value)
    
    return (f"Hex: {hex(value)}\n"
            f"Bin: {bin(value)}\n"
            f"Oct: {oct(value)}\n"
            f"Dec: {value}")


if __name__ == "__main__":
    calc = Calculator()
    
    # Example usage
    print("Example: Adding 0x10 + 0b1010")
    result = calc.add("0x10", "0b1010")
    print(format_result(result))
    print()
    
    print("Example: XOR 0xFF and 0xAA")
    result = calc.xor("0xFF", "0xAA")
    print(format_result(result))

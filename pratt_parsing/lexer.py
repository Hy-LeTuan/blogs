import re
from typing import Final

TOKEN_SPECIFICATION : list[tuple[str, str]]= [
    ('NUMBER',   r'\d+(\.\d*)?'),  # Integer or decimal number
    ('PLUS',     r'\+'),           # Addition operator
    ('MINUS',    r'-'),            # Subtraction operator
    ('TIMES',    r'\*'),           # Multiplication operator
    ('DIVIDE',   r'/'),            # Division operator
    ('EXPONENT',   r'\^'),            # Division operator
    ('LPAREN',   r'\('),           # Left parenthesis
    ('RPAREN',   r'\)'),           # Right parenthesis
    ('WS',       r'\s+'),          # Whitespace (to be ignored)
    ('MISMATCH', r'.'),            # Any other character (error handling)
]

class Lexer:
    def __init__(self, text : str):
        self.text : Final = text
        self.tokens : list[str] = []
        self.regex : Final = re.compile('|'.join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPECIFICATION))

    def tokenize(self):
        for match in self.regex.finditer(self.text):
            kind = match.lastgroup
            value = match.group()
            
            if kind == "WS":
                continue
            elif kind == "MISMATCH":
                raise RuntimeError(f"Unexpected character: {value!r}")
            
            self.tokens.append(value)

        return self.tokens

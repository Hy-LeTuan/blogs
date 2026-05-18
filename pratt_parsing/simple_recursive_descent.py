from typing import override
from lexer import Lexer
from nodes import Expr, Binary, Unary, Number
from parser import BaseParser

class RDParser(BaseParser):
    def __init__(self, tokens : list[str]):
        super().__init__(tokens)

    @override
    def expr(self) -> Expr:
        self.calls += 1
        return self.factor()

    def factor(self):
        self.calls += 1

        expr = self.term()

        while self.peek() == '+' or self.peek() == '-':
            op = self.peek()
            self.advance()

            right = self.term()

            expr = Binary(op, expr, right)

        return expr

    def term(self):
        self.calls += 1

        expr = self.exponent()

        while self.peek() == '*' or self.peek() == '/':
            op = self.peek()
            self.advance()

            right = self.exponent()

            expr = Binary(op, expr, right)

        return expr

    def exponent(self):
        self.calls += 1

        expr = self.unary()

        while self.peek() == '^':
            self.advance()

            right = self.exponent()

            expr = Binary('^', expr, right)

        return expr

    def unary(self):
        self.calls += 1

        if (self.tokens[self.curr] == '-' or self.tokens[self.curr] == '+'):
            op = self.tokens[self.curr]
            self.advance()

            expr = self.unary()

            return Unary(op, expr)
        else:
            return self.primary()

    def primary(self):
        self.calls += 1

        if self.tokens[self.curr] == '(':
            self.advance()

            expr = self.expr()

            # consume closing brackets
            self.advance()

            return expr

        return self.number()

    def number(self):
        self.calls += 1

        num : float = float(self.tokens[self.curr])
        self.advance()

        return Number(num)
    
if __name__ == "__main__":
    code = "3.14 * (10 + 2) - -5"
    
    line = input()

    while line and len(line) > 0 and line != "q":
        lexer = Lexer(line)
        tokens = lexer.tokenize()

        parser = RDParser(tokens)
        expr = parser.expr()

        print(expr.display())
        print(f"Expr has result: {expr.execute()}")
        print(f"Number of function calls: {parser.numcalls()}")

        line = input()

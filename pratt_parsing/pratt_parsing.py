from typing import override
from lexer import Lexer
from nodes import Expr, Binary, Unary, Number
from parser import BaseParser

PRECEDENCES: dict[str, tuple[int, int]] = {
        "+": (1, 1), # '+'
        "-": (1, 1), # '-'
        "*": (2, 2), # '*'
        "/": (2, 2), # '/'
        "^": (4, 3), # '^'
}

PREFIX_PRECEDENCE : int = 10

class PrattParser(BaseParser):

    def __init__(self, tokens : list[str]):
        super().__init__(tokens)

    def number(self):
        self.calls += 1
        num : float = float(self.tokens[self.curr])
        self.advance()

        return Number(num)

    def primary(self):
        self.calls += 1
        if self.peek() == '(':
            self.advance()

            expr = self.parse(0)

            # consume the closing brace
            self.advance()

            return expr
        else:
            return self.number()
    
    def parse(self, precedence: int) -> Expr:
        self.calls += 1
        op = self.peek()

        # prefix expression
        if op == "+" or op == "-": 
            self.advance()
            expr = self.parse(PREFIX_PRECEDENCE)
            expr = Unary(op, expr)
        else:
            expr = self.primary()

        # infix expression
        while self.peek() in PRECEDENCES and PRECEDENCES[self.peek()][0] > precedence:
            binop = self.peek()

            # advance to skip the operator
            self.advance()

            # call parse with binop's right precedence
            right = self.parse(PRECEDENCES[binop][1])

            expr = Binary(binop, expr, right)

        return expr

    @override
    def expr(self) -> Expr:
        return self.parse(0)


if __name__ == "__main__":
    line = input()

    while line and len(line) > 0 and line != "q":
        lexer = Lexer(line)
        tokens = lexer.tokenize()

        parser = PrattParser(tokens)
        expr = parser.expr()

        print(expr.display())
        print(f"Expr has result: {expr.execute()}")
        print(f"Number of function calls: {parser.numcalls()}")

        line = input()

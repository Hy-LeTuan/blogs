from nodes import Expr

class BaseParser:
    def __init__(self, tokens : list[str]):
        self.tokens : list[str] = tokens
        self.curr : int = 0
        self.calls : int = 0

    def advance(self):
        if self.curr + 1 < len(self.tokens):
            self.curr += 1

    def peek(self):
        if self.curr >= len(self.tokens):
            return '\0'

        return self.tokens[self.curr]

    def numcalls(self):
        return self.calls

    def reload(self, tokens: list[str]):
        self.tokens = tokens
        self.curr = 0
        self.calls = 0

    def expr(self) -> Expr:
        return Expr()


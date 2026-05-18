from shutil import ExecError
from typing import override

class Expr:
    def __init__(self):
        pass

    def display(self) -> str:
        return ""

    def execute(self) -> float:
        return 0

class Binary(Expr):
    def __init__(self, op: str, left: Expr, right: Expr):
        super().__init__()
        self.op : str = op
        self.left : Expr = left
        self.right : Expr = right

    @override
    def display(self):
        return f"Binary<{self.left.display()} '{self.op}' {self.right.display()}>"

    @override
    def execute(self) -> float:
        left = self.left.execute()
        right = self.right.execute()

        if self.op == '+':
            return left + right
        elif self.op == '-':
            return left - right
        elif self.op == '*':
            return left * right
        elif self.op == '/':
            return left / right
        elif self.op == '^':
            return left ** right
        else:
            raise ExecError("Error, binary operator not recognized.")


class Unary(Expr):
    def __init__(self, op : str, expr : Expr):
        super().__init__()

        self.op : str = op
        self.expr : Expr = expr

    @override
    def display(self) -> str:
        return f"Unary<'{self.op}' {self.expr.display()}>"

    @override
    def execute(self) -> float:
        if self.op == '-':
            return -1 * self.expr.execute()
        else:
            return self.expr.execute()

class Number(Expr):
    def __init__(self, num : float):
        super().__init__()
        self.num : float = num
    
    @override
    def display(self) -> str:
        return f"{self.num:.2f}"

    @override
    def execute(self) -> float:
        return self.num

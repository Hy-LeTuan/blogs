import sys
from simple_recursive_descent import RDParser
from pratt_parsing import PrattParser
from lexer import Lexer
import time
from pathlib import Path

if __name__ == "__main__":
    ptype = sys.argv[1]

    if ptype == "pratt":
        parser = PrattParser([])
    else:
        parser = RDParser([])

    if len(sys.argv) == 2:
        line = input()

        while line and len(line) > 0 and line != "q":
            lexer = Lexer(line)
            tokens = lexer.tokenize()

            parser.reload(tokens)
            expr = parser.expr()

            print(expr.display())
            print(f"Expr has result: {expr.execute()}")
            print(f"Number of function calls: {parser.numcalls()}")

            line = input()
    else:
        total_time  : float = 0
        cnt = 30
        total_calls = 0
        single_call = 0
        input_type = Path(sys.argv[2]).stem
        output_file =  f"pratt_{input_type}.out" if ptype == "pratt" else f"rd_{input_type}.out"

        # the number of iterations
        # the next "iterations" line store the time for each iteration
        # the last line stores the number of function call 

        with open(output_file, "w") as out:
            _ = out.write(f"{cnt}\n")

            with open(sys.argv[2], 'r') as f:
                lines = f.readlines()

                for i in range(cnt):
                    begin = time.time()
                    for line in lines:
                        lexer = Lexer(line)
                        tokens = lexer.tokenize()

                        parser.reload(tokens)

                        expr = parser.expr()
                        total_calls += parser.numcalls()

                        if i == cnt - 1:
                            single_call += parser.numcalls()
                    end = time.time()

                    iter_time = end - begin
                    _ = out.write(f"{iter_time}\n")

                    print(f"Time for iter {i}: {iter_time:.6f} seconds.")
                    total_time += iter_time

            print(f"Total number of function calls: {total_calls}.")
            _ = out.write(f"{single_call}\n")

            print(f"Average time for {cnt} iterations: {(total_time / cnt):.6f} seconds.")



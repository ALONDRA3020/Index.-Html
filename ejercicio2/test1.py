from antlr4 import *
from Expr1Lexer import Expr1Lexer
from Expr1Parser import Expr1Parser

def test_expression(input_expr):
    # Crear flujo de entrada
    input_stream = InputStream(input_expr)

    # Lexer
    lexer = Expr1Lexer(input_stream)
    token_stream = CommonTokenStream(lexer)

    # Parser
    parser = Expr1Parser(token_stream)
    tree = parser.expr()

    # Mostrar árbol sintáctico
    print(f"Entrada: {input_expr}")
    print(tree.toStringTree(recog=parser))


# Terminal ingreso
test_expression(input("~/alondra-->"))

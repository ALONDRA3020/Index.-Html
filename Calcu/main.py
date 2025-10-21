from antlr4 import *
from ArithmeticLexer import ArithmeticLexer
from ArithmeticParser import ArithmeticParser
from EvalVisitor import EvalVisitor

def evaluate_expression(expr: str):
    #Crear el flujo de entrada
    input_stream = InputStream(expr)

    lexer = ArithmeticLexer(input_stream)
    token_stream =  CommonTokenStream(lexer)

    #Parser
    parser = ArithmeticParser(token_stream)
    tree = parser.expr()

    #EvalVisitor
    
 
    resultado=EvalVisitor()
    r=resultado.visit(tree)


    #Mostrar arbol sintactico
    print(f"Entrada: {expr}")
    print(tree.toStringTree(recog=parser))
    print(f"El resultado es :{r}")
evaluate_expression(input('alo --> '))
  #ejecutar: antlr4 -Dlanguage=Python3 -visitor Expr.g

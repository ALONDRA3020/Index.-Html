from MiniLangVisitor import *
from MiniLangParser import MiniLangParser

class EvalVisitor(MiniLangVisitor):
    def visitMulDiv(self, ctx:MiniLangParser.ExprContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.op.text == '*':
            return left * right
        else:
            if right == 0:
                raise ValueError("División por cero")
        return left / right
    def visitVariable(self, ctx):
        var_name = ctx.ID().getText()
        if var_name not in self.memory:
         raise NameError(f"Variable '{var_name}' no definida")
        return self.memory[var_name]
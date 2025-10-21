grammar Arithmetic ;

expr : DIGIT OP DIGIT EOF ;

DIGIT : [0-9] ;

OP : '+'| '-' | '*' | '/' ;
WS : [\t\r\n] + -> skip ;

//ejecutar: antlr4 -Dlanguage=Python3 -visitor Expr.g
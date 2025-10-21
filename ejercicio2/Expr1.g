grammar Expr1 ;

// Regla inicial
expr : DIGIT OP DIGIT EOF ;

// Tokens catch
DIGIT : [0-9] ;
OP :'+' | '-' | '*' | '/' ;

// Ignorar espacios
WS : [\t\r\n] + -> skip ;


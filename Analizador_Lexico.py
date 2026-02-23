import re

# Definición de tokens
TOKENS = [
    ('COMENTARIO', r'#.*'),
    ('NUMERO', r'\d+'),
    ('IDENTIFICADOR', r'[a-zA-Z_][a-zA-Z_0-9]*'),
    ('OPERADOR', r'[\+\-\*/=]'),
    ('PARENTESIS', r'[\(\)]'),
    ('LLAVE', r'[\{\}]'),
    ('PUNTO_Y_COMA', r';'),
    ('ESPACIO', r'\s+'),
]

def analizador_lexico(codigo):
    tabla = []
    
    while codigo:
        match = None
        
        for token_tipo, patron in TOKENS:
            regex = re.compile(patron)
            match = regex.match(codigo)
            
            if match:
                lexema = match.group(0)
                
                if token_tipo not in ['ESPACIO', 'COMENTARIO']:
                    tabla.append((lexema, token_tipo))
                
                codigo = codigo[len(lexema):]
                break
        
        if not match:
            print("Error léxico:", codigo[0])
            codigo = codigo[1:]
    
    return tabla


codigo_fuente = """
a = 5;
b = 10;
resultado = a * b + 3;
"""

resultado = analizador_lexico(codigo_fuente)

print("Tabla Lexema → Token\n")
for lexema, token in resultado:
    print(f"{lexema} → {token}")
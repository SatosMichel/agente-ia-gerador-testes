# Funções de exemplo para testes

def soma(a, b):
    """Esta função retorna a soma de dois números."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ambos os operandos devem ser números.")
    return a + b

def subtrai(a, b):
    """Esta função retorna a subtração de dois números."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ambos os operandos devem ser números.")
    return a - b

def divisao(a, b):
    """Esta função retorna a divisão de a por b."""
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ambos os operandos devem ser números.")
    return a / b
# ...existing code...

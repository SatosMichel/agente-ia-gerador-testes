import pytest
from funcoes_exemplo import soma, divisao

def test_soma_sucesso():
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0
    assert soma(2.5, 3.5) == 6.0

def test_soma_tipo_invalido():
    with pytest.raises(TypeError):
        soma("2", 3)
    with pytest.raises(TypeError):
        soma(2, None)

def test_divisao_sucesso():
    assert divisao(6, 2) == 3
    assert divisao(7.5, 2.5) == 3.0

def test_divisao_por_zero():
    with pytest.raises(ValueError):
        divisao(5, 0)

def test_divisao_tipo_invalido():
    with pytest.raises(TypeError):
        divisao("6", 2)
    with pytest.raises(TypeError):
        divisao(6, "2")

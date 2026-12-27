# Conversor de unidades

Programa de linha de comandos em Python para converter quilómetros, milhas, quilogramas, libras, Celsius e Fahrenheit.

## Como usar

1. Corre o programa:
   `python conversor.py`
2. Escolhe a conversão no menu e escreve o valor.

## Testes

O projeto tem testes automáticos em `test_conversor.py`. Para os correr:

1. Instala o pytest:
   `sudo pacman -S python-pytest`
2. Corre os testes:
   `pytest`

Se todos passarem, aparece `4 passed`.

## O que aprendi
- Criar funções para cada conversão
- Usar `float()` para ler números decimais
- Tratar erros com `try/except`
- Escrever testes automáticos com `pytest`
- Separar o menu numa função `main()`

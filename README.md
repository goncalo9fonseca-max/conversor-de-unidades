# Conversor de unidades

Programa de linha de comandos em Python para converter unidades de comprimento, massa, temperatura e volume.

## Conversões disponíveis

- Quilómetros e milhas
- Quilogramas e libras
- Celsius e Fahrenheit
- Metros e pés
- Litros e galões

## Como usar

1. Corre o programa:
   `python conversor.py`
2. Escolhe a conversão no menu e escreve o valor.
3. Escolhe `0` para sair.

## Testes

Para correr os testes:

1. Instala o pytest:
   `sudo pacman -S python-pytest`
2. Corre:
   `pytest`

Se todos passarem, aparece `9 passed`.

## O que aprendi
- Guardar conversões numa tabela (dicionário) em vez de cadeias de `if`
- Criar um menu a partir dessa tabela
- Escrever testes automáticos com `pytest`

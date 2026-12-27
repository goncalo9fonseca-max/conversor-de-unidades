import pytest
from conversor import (
    km_para_milhas,
    milhas_para_km,
    celsius_para_fahrenheit,
    fahrenheit_para_celsius,
    metros_para_pes,
    pes_para_metros,
    litros_para_galoes,
    galoes_para_litros,
    CONVERSOES,
)

def test_km_para_milhas():
    assert round(km_para_milhas(10), 2) == 6.21

def test_milhas_para_km():
    assert round(milhas_para_km(10), 2) == 16.09

def test_celsius_para_fahrenheit():
    assert celsius_para_fahrenheit(0) == 32
    assert celsius_para_fahrenheit(100) == 212

def test_fahrenheit_para_celsius():
    assert fahrenheit_para_celsius(32) == 0
    assert fahrenheit_para_celsius(212) == 100

def test_metros_para_pes():
    assert round(metros_para_pes(1), 2) == 3.28

def test_pes_para_metros():
    assert round(pes_para_metros(3.28084), 2) == 1.0

def test_litros_para_galoes():
    assert round(litros_para_galoes(10), 2) == 2.64

def test_galoes_para_litros():
    assert round(galoes_para_litros(1), 2) == 3.79

def test_menu_tem_todas_as_conversoes():
    assert len(CONVERSOES) == 10
    assert CONVERSOES["7"][2] is metros_para_pes

from conversor import (
    km_para_milhas,
    milhas_para_km,
    celsius_para_fahrenheit,
    fahrenheit_para_celsius,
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

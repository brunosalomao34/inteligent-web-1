"""Regras de negócio do IMC (sem dependência de HTTP)."""


def calcular_imc(peso: float, altura: float) -> float:
    """IMC = peso (kg) / altura² (m)."""
    if peso <= 0 or altura <= 0:
        raise ValueError("peso e altura devem ser maiores que zero")
    return peso / (altura ** 2)


def classificar(imc: float) -> str:
    if imc < 18.5:
        return "Magreza"
    if imc <= 24.9:
        return "Normal"
    if imc <= 30:
        return "Sobrepeso"
    return "Obesidade"

"""
Funciones para estudiar la transmisibilidad y el aislamiento
de vibraciones en un sistema de un grado de libertad.
"""

import numpy as np


def natural_frequency(mass: float, stiffness: float) -> float:
    """
    Calcula la frecuencia natural angular.

    Parameters
    ----------
    mass : float
        Masa del sistema en kg.
    stiffness : float
        Rigidez del sistema en N/m.

    Returns
    -------
    float
        Frecuencia natural angular en rad/s.
    """
    if mass <= 0:
        raise ValueError("La masa debe ser mayor que cero.")

    if stiffness <= 0:
        raise ValueError("La rigidez debe ser mayor que cero.")

    return np.sqrt(stiffness / mass)


def damping_ratio(
    mass: float,
    stiffness: float,
    damping: float,
) -> float:
    """
    Calcula la razón de amortiguamiento zeta.
    """
    omega_n = natural_frequency(mass, stiffness)

    return damping / (2.0 * mass * omega_n)


def transmissibility(
    frequency_ratio,
    damping_ratio_value: float,
):
    """
    Calcula la transmisibilidad de fuerza o movimiento.

    T(r, zeta) =
        sqrt(
            [1 + (2*zeta*r)^2] /
            [(1-r^2)^2 + (2*zeta*r)^2]
        )
    """
    r = np.asarray(frequency_ratio, dtype=float)
    zeta = float(damping_ratio_value)

    if zeta < 0:
        raise ValueError(
            "La razón de amortiguamiento no puede ser negativa."
        )

    numerator = 1.0 + (2.0 * zeta * r) ** 2
    denominator = (1.0 - r**2) ** 2 + (2.0 * zeta * r) ** 2

    return np.sqrt(numerator / denominator)


def transmissibility_db(
    frequency_ratio,
    damping_ratio_value: float,
):
    """
    Calcula la transmisibilidad en decibeles.
    """
    value = transmissibility(
        frequency_ratio,
        damping_ratio_value,
    )

    return 20.0 * np.log10(value)


def static_deflection(
    mass,
    stiffness,
    gravity: float = 9.81,
):
    """
    Calcula la deflexión estática:

        delta = m*g/k

    Acepta valores escalares y arreglos de NumPy.
    """
    mass_array = np.asarray(mass, dtype=float)
    stiffness_array = np.asarray(stiffness, dtype=float)

    if np.any(mass_array <= 0):
        raise ValueError(
            "Todos los valores de masa deben ser mayores que cero."
        )

    if np.any(stiffness_array <= 0):
        raise ValueError(
            "Todos los valores de rigidez deben ser mayores que cero."
        )

    if gravity <= 0:
        raise ValueError(
            "La aceleración de gravedad debe ser mayor que cero."
        )

    return mass_array * gravity / stiffness_array


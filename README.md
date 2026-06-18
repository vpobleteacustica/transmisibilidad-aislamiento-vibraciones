cat > README.md <<'EOF'
# Transmisibilidad y aislamiento de vibraciones

Material de apoyo para el curso de **Vibraciones**.

## Objetivos

- Estudiar la transmisibilidad de fuerza.
- Analizar el efecto de la razón de frecuencias.
- Identificar la región de resonancia.
- Identificar la región de aislamiento.
- Evaluar el efecto del amortiguamiento.
- Relacionar el aislamiento con la deflexión estática.

## Modelo

Para un sistema de un grado de libertad, la transmisibilidad de fuerza está dada por:

$$
T_F(r,\zeta)
=
\sqrt{
\frac{1+(2\zeta r)^2}
{(1-r^2)^2+(2\zeta r)^2}
}
$$

donde:

- $r=\omega/\omega_n$ es la razón de frecuencias.
- $\zeta$ es la razón de amortiguamiento.
- $\omega_n=\sqrt{k/m}$ es la frecuencia natural angular.
- $m$ es la masa del sistema.
- $k$ es la rigidez total.
- $c$ es el coeficiente de amortiguamiento viscoso.

La razón de amortiguamiento se define como:

$$
\zeta=\frac{c}{2m\omega_n}
$$

## Regiones de funcionamiento

Cuando:

$$
T_F>1
$$

existe **amplificación** de la fuerza transmitida.

Cuando:

$$
T_F=1
$$

la amplitud de la fuerza transmitida es igual a la amplitud de la fuerza excitadora.

Cuando:

$$
T_F<1
$$

el sistema se encuentra en la región de **aislamiento**.

La región de aislamiento comienza cuando:

$$
r>\sqrt{2}
$$

## Interpretación del amortiguamiento

El amortiguamiento tiene un efecto diferente según la región de operación:

- Cerca de la resonancia, aumentar $\zeta$ reduce la amplificación.
- En la región de aislamiento, un amortiguamiento elevado puede aumentar la fuerza transmitida.

Por tanto, un mayor amortiguamiento no implica necesariamente un mejor aislamiento en todas las frecuencias.

## Deflexión estática

La deflexión estática de los aisladores está dada por:

$$
\delta_{\mathrm{est}}=\frac{mg}{k}
$$

Reducir la rigidez puede mejorar el aislamiento, pero también aumenta la deflexión estática. Por ello, el diseño requiere equilibrar ambos criterios.

## Estructura del repositorio

```text
.
├── notebooks/
│   └── 01_transmisibilidad_fuerza.ipynb
├── src/
│   ├── __init__.py
│   └── transmissibility.py
├── figures/
├── data/
├── solutions/
├── README.md
├── requirements.txt
└── .gitignore
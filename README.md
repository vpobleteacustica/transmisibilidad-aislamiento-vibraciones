# Transmisibilidad y aislamiento de vibraciones

Material de apoyo para el curso de Vibraciones.

## Objetivos

- Estudiar la transmisibilidad de fuerza.
- Analizar el efecto de la razón de frecuencias.
- Identificar la región de resonancia.
- Identificar la región de aislamiento.
- Evaluar el efecto del amortiguamiento.
- Relacionar aislamiento y deflexión estática.

## Modelo

Para un sistema de un grado de libertad, la transmisibilidad es:

\[
T(r,\zeta)
=
\sqrt{
\frac{1+(2\zeta r)^2}
{(1-r^2)^2+(2\zeta r)^2}
}
\]

donde:

- \(r=\omega/\omega_n\) es la razón de frecuencias.
- \(\zeta\) es la razón de amortiguamiento.
- \(\omega_n=\sqrt{k/m}\) es la frecuencia natural angular.

La región de aislamiento comienza cuando:

\[
r>\sqrt{2}.
\]

## Estructura

```text
.
├── notebooks/
├── src/
├── figures/
├── solutions/
├── data/
├── README.md
├── requirements.txt
└── .gitignore

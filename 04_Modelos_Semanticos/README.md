# Modelos semánticos

Este módulo estudia cómo descubrir estructura latente y representar palabras mediante vectores.

## Contenido matemático

- LSA aproxima una matriz documento-término mediante una factorización de bajo rango \(X\approx U_k\Sigma_k V_k^T\).
- La aproximación óptima de rango \(k\) se relaciona con el teorema de Eckart-Young.
- El error puede medirse con la norma de Frobenius, \(\|X-X_k\|_F\).

## Cuadernos

- [LSA y SVD](01_LSA/codigo.ipynb)
- [Embeddings](02_Embeddings/codigo.ipynb)

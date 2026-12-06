# Representación vectorial y similitud

Este módulo transforma documentos en vectores para permitir operaciones geométricas y estadísticas.

## Contenido matemático

Para documentos \(d_i\), términos \(t_j\) y matriz \(X\in\mathbb{R}^{m\times n}\):

- BoW: \(x_{ij}=c(t_j,d_i)\).
- TF-IDF: \(tfidf(t,d)=tf(t,d)\log(N/df(t))\).
- Coseno: \(sim(u,v)=u\cdot v/(||u||_2||v||_2)\).

## Cuadernos

- [Bag-of-Words](01_BoW/codigo.ipynb)
- [TF-IDF](02_TF_IDF/codigo.ipynb)
- [N-gramas](03_Ngramas/codigo.ipynb)

## Interpretación

La normalización y la medida de similitud deben elegirse según el corpus. Un conteo crudo favorece documentos largos; el coseno reduce ese efecto al comparar direcciones.

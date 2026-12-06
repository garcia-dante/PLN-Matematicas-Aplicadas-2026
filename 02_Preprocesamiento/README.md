# Preprocesamiento y morfología

El preprocesamiento transforma texto no estructurado en una representación más estable para los modelos posteriores.

## Contenido matemático

- La tokenización define una función \(\tau:\Sigma^*\rightarrow T^*\) que mapea texto a una secuencia de tokens.
- La normalización busca reducir variaciones equivalentes mediante una transformación \(n(t)\).
- Las clases de equivalencia permiten agrupar variantes mediante una relación de equivalencia; el stemming y la lematización implementan aproximaciones distintas de ese agrupamiento.

## Cuadernos

- [Preprocesamiento básico](01_Basico/codigo.ipynb)
- [Expresiones regulares](02_Avanzado/codigo.ipynb)

## Interpretación

La eliminación de stopwords reduce dimensiones poco discriminativas, pero puede eliminar señales útiles según el dominio. Conviene medir el efecto antes y después de aplicar el filtro.

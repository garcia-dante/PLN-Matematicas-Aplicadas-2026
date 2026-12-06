# PLN - Matemáticas Aplicadas 2026

Portafolio académico del curso **Procesamiento de Lenguaje Natural**, elaborado por **Dante Alejandro García Cruz**. El proyecto integra teoría, implementaciones reproducibles en Python y recursos adicionales organizados por temas.

## Objetivos de aprendizaje

- Conectar fundamentos matemáticos de álgebra lineal, probabilidad y teoría de conjuntos con aplicaciones de PLN.
- Organizar y comparar métodos de preprocesamiento y representación textual.
- Implementar modelos semánticos y clasificadores con visualización e interpretación de resultados.
- Mantener un repositorio reproducible, navegable y documentado.

## Contenido

| Módulo | Contenido | Cuadernos |
|---|---|---|
| [01 - Fundamentos de PLN](01_Fundamentos_PLN/) | Introducción e historia del PLN | [Introducción](01_Fundamentos_PLN/01_Introduccion/codigo.ipynb) · [Historia](01_Fundamentos_PLN/02_Historia/codigo.ipynb) |
| [02 - Preprocesamiento](02_Preprocesamiento/) | Tokenización, normalización, stopwords y expresiones regulares | [Básico](02_Preprocesamiento/01_Basico/codigo.ipynb) · [Avanzado](02_Preprocesamiento/02_Avanzado/codigo.ipynb) |
| [03 - Representación vectorial](03_Representacion_Vectorial/) | BoW, TF-IDF, n-gramas y frecuencias | [BoW](03_Representacion_Vectorial/01_BoW/codigo.ipynb) · [TF-IDF](03_Representacion_Vectorial/02_TF_IDF/codigo.ipynb) · [N-gramas](03_Representacion_Vectorial/03_Ngramas/codigo.ipynb) |
| [04 - Modelos semánticos](04_Modelos_Semanticos/) | SVD/LSA y embeddings distribuidos | [LSA](04_Modelos_Semanticos/01_LSA/codigo.ipynb) · [Embeddings](04_Modelos_Semanticos/02_Embeddings/codigo.ipynb) |
| [05 - Modelos avanzados](05_Modelos_Avanzados/) | Redes neuronales y clasificación de texto | [Redes neuronales](05_Modelos_Avanzados/01_Redes_Neuronales/codigo.ipynb) · [Clasificación](05_Modelos_Avanzados/02_Clasificacion/codigo.ipynb) |

Los recursos auxiliares, algunos usados directamente en clases, se encuentran en [recursos](recursos/).

## Instalación

Se recomienda Python 3.10 o una versión compatible.

```bash
git clone https://github.com/garcia-dante/PLN-Matematicas-Aplicadas-2026.git
cd PLN-Matematicas-Aplicadas-2026
python -m venv .venv
```

En Windows:

```powershell
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user --name pln-2026 --display-name "PLN 2026"
```

Para ejecutar localmente:

```bash
jupyter notebook
```

También pueden abrirse los notebooks directamente en Google Colab. Si un cuaderno solicita paquetes adicionales, la dependencia debe quedar registrada en `requirements.txt`.

## Reproducibilidad

- La mayoría de los ejemplos usa semillas aleatorias o datos locales incluidos en el repositorio.
- Las ejecuciones que usan modelos descargables requieren conexión a Internet la primera vez.
- Los cuadernos deben ejecutarse desde sus carpetas o con rutas relativas al repositorio.
- Los archivos temporales y los checkpoints de Jupyter están excluidos mediante `.gitignore`.

## Recursos y referencias

- Jurafsky, D. y Martin, J. H. *Speech and Language Processing*.
- Manning, C. D., Raghavan, P. y Schütze, H. *Introduction to Information Retrieval*.
- Documentación oficial de [NLTK](https://www.nltk.org/), [spaCy](https://spacy.io/), [scikit-learn](https://scikit-learn.org/) y [TensorFlow](https://www.tensorflow.org/).
- S. Russell y P. Norvig. *Artificial Intelligence: A Modern Approach*.

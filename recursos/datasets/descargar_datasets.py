"""
Script para descargar datasets comunes de PLN
"""

import os
import pandas as pd
from sklearn.datasets import fetch_20newsgroups

def descargar_sms_spam():
    """Descarga el dataset de SMS Spam Collection"""
    url = 'https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv'
    sms = pd.read_csv(url, sep='\t', header=None, names=['label', 'text'])
    sms.to_csv('sms_spam.csv', index=False)
    print("Dataset SMS Spam descargado: sms_spam.csv")

def descargar_20newsgroups():
    """Descarga el dataset 20 Newsgroups"""
    newsgroups = fetch_20newsgroups(subset='all')
    df = pd.DataFrame({'text': newsgroups.data, 'target': newsgroups.target})
    df.to_csv('20newsgroups.csv', index=False)
    print("Dataset 20 Newsgroups descargado: 20newsgroups.csv")

if __name__ == "__main__":
    print("Descargando datasets...")
    descargar_sms_spam()
    descargar_20newsgroups()
    print("Descarga completada")

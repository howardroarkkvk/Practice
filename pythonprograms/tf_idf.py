# TF-IDF -> this is about term frequency and Inverse Document Frequency calculation 

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
import numpy as np

docs=[
    "i love machine learning",
    "machine learning is powerful",
    "i love pizza"
]

vectorizer=TfidfVectorizer(input='content')
X=vectorizer.fit_transform(docs)
print(X)
print(vectorizer.get_feature_names_out())

df=pd.DataFrame(X.toarray(),columns=vectorizer.get_feature_names_out())
df
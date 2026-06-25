import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer

#Corpus de exemplo
corpus = [
    "gato bonito",
    "cachorro bonito",
    "gato e cachorro"
]

# Inicializar o vetorizador TF-IDF
vectorizer = TfidfVectorizer()

# Transformar o corpus em uma matriz TF-IDF
X_tfidf = vectorizer.fit_transform(corpus)

# Obter os nomes das palavras (vocabulario)
palavras = vectorizer.get_feature_names_out()

# Converter a matriz esparsa para um DataFrame
df_tfidf = pd.DataFrame(X_tfidf.toarray(), columns=palavras)

# Mostrar a matriz TF-IDF
print("🔢 Matriz TF-IDF:")
print(df_tfidf)

# Somar os valores TF-IDF de cada palavra no corpus
frequencias_tfidf = df_tfidf.sum().sort_values(ascending=False)

# Criar um DataFrame com os resultados
df_freq = pd.DataFrame({
    'Palavra': frequencias_tfidf.index,
    'Peso_TFIDF': frequencias_tfidf.values
})

# Mostrar as palavras mais importantes no corpus
print("\n Palavras mais relevantes segundo TF-IDF:")
print(df_freq)
 
# Plotar gráfico de barras
plt.figure(figsize=(8,5))
plt.bar(df_freq['Palavra'], df_freq['Peso_TFIDF'], color='skyblue')
plt.title('Frequência relativa (peso) das palavras no corpus com TF-IDF')
plt.xlabel('Palavra')
plt.ylabel('Peso TF-IDF no corpus')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
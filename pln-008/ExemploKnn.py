#pip install scikit-learn
# Importando bibliotecas
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

# 1. Dataset de exemplo (spam vs ham)
textos = [
    "Ganhe dinheiro fácil agora",
    "Reunião marcada para as 14h",
    "Compre já, promoção imperdível",
    "Vamos almoçar hoje?",
    "Você foi selecionado para um prêmio",
    "Preciso da ata da última reunião",
    "Clique aqui e ganhe um brinde",
    "Bom dia, tudo bem?",
    "Seu empréstimo foi aprovado",
    "Confirmar presença na conferência"
]

rotulos = [
    "spam",  # 1
    "ham",   # 2
    "spam",  # 3
    "ham",   # 4
    "spam",  # 5
    "ham",   # 6
    "spam",  # 7
    "ham",   # 8
    "spam",  # 9
    "ham"    #10
]

# 2. Vetorização com TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(textos)  # transforma texto em vetor numérico
y = rotulos  # classes

# 3. Dividir treino e teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 4. Treinar modelo KNN (K=3)
knn = KNeighborsClassifier(n_neighbors=3, metric='euclidean')  # cosseno exige ajuste extra
knn.fit(X_train, y_train)

# 5. Predizer no conjunto de teste
y_pred = knn.predict(X_test)

# 6. Avaliação do modelo
acc = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, pos_label="spam")

# 7. Resultados
print("Resultados da classificação com KNN:")
print(f"Acurácia: {acc:.2f}")
print(f"F1-score (classe 'spam'): {f1:.2f}")

# 8. Mostrar previsões
print("\nPrevisões:")
for texto, real, pred in zip(vectorizer.inverse_transform(X_test), y_test, y_pred):
    print(f"Texto: {' '.join(texto)}\n  Classe Real: {real} | Predita: {pred}\n")
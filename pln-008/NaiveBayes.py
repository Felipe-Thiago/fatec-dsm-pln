#pip install scikit-learn

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

# Exemplo: mensagens SMS
textos = [
    "Ganhe dinheiro rápido",          # spam
    "Reunião com o chefe",            # ham
    "Oferta exclusiva para você",     # spam
    "Vamos sair hoje?",               # ham
    "Clique aqui para resgatar",      # spam
    "Não se esqueça da reunião",      # ham
    "Oferta limitada por tempo",      # spam
    "Preciso de ajuda com o projeto", # ham
]

rotulos = ["spam", "ham", "spam", "ham", "spam", "ham", "spam", "ham"]

# Vetorização
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(textos)
y = rotulos

# Dividir dados
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.8, random_state=42)

# Treinar modelo
modelo = MultinomialNB()
modelo.fit(X_train, y_train)

# Predição
y_pred = modelo.predict(X_test)

# Avaliação
print("Acurácia:", accuracy_score(y_test, y_pred))
print("F1-score:", f1_score(y_test, y_pred, pos_label='spam'))

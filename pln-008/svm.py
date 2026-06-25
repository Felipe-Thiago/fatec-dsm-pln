#pip install scikit-learn

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, classification_report

# Dados maiores
textos = [
    "Ganhe dinheiro agora", "Reunião às 14h", "Oferta imperdível",
    "Vamos tomar um café?", "Você foi selecionado", "Preciso da ata",
    "Clique aqui e ganhe", "Tudo bem com você?", "Oferta exclusiva pra você",
    "Está disponível para reunião hoje?"
]
rotulos = [
    "spam", "ham", "spam", "ham", "spam",
    "ham", "spam", "ham", "spam", "ham"
]

# Vetorização
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(textos)
y = rotulos

# Split com estratificação
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42
)

# Treinar SVM
svm = LinearSVC()
svm.fit(X_train, y_train)

# Predição
y_pred = svm.predict(X_test)

# Avaliação
print("Acurácia:", accuracy_score(y_test, y_pred))
print("F1 (spam):", f1_score(y_test, y_pred, pos_label='spam'))
print("Relatório de Classificação:")
print(classification_report(y_test, y_pred, target_names=['ham', 'spam'], zero_division=0))

#pip install scikit-learn

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, classification_report

from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier

# Datasets de exemplo

textos = [
    "Ganhe dinheiro agora",               # spam
    "Reunião às 14h",                     # ham
    "Oferta imperdível",                  # spam
    "Vamos tomar um café?",               # ham
    "Você foi selecionado",               # spam
    "Preciso da ata",                     # ham
    "Clique aqui e ganhe",                # spam
    "Tudo bem com você?",                 # ham
    "Oferta exclusiva pra você",          # spam 
    "Está disponível para reunião hoje?", # ham
    
    "Ganhe dinheiro rápido",              # spam
    "Reunião com o chefe",                # ham
    "Oferta exclusiva para você",         # spam
    "Vamos sair hoje?",                   # ham
    "Clique aqui para resgatar",          # spam
    "Não se esqueça da reunião",          # ham
    "Oferta limitada por tempo",          # spam
    "Preciso de ajuda com o projeto",     # ham

    "Ganhe dinheiro fácil agora",          # spam
    "Reunião marcada para as 21h30",       # ham
    "Compre já, promoção imperdível",      # spam
    "Vamos almoçar hoje?",                 # ham
    "Você foi selecionado para um prêmio", # spam
    "Preciso da ata da última reunião",    # ham
    "Clique aqui e ganhe um brinde",       # spam
    "Bom dia, tudo bem?",                  # ham
    "Seu empréstimo foi aprovado",         # spam
    "Confirmar presença na conferência"    # ham


]

rotulos = [
    "spam", "ham", "spam", "ham", "spam",
    "ham", "spam", "ham", "spam", "ham",

    "spam", "ham", "spam", "ham", "spam", "ham", "spam", "ham",

    "spam",  
    "ham",   
    "spam",  
    "ham",   
    "spam",  
    "ham",   
    "spam",  
    "ham",   
    "spam",  
    "ham"
]

# Vetorização (TF-IDF)
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(textos)
y = rotulos

# Divisão dos dados em treino e teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.8, random_state=42)

# Treino e predição SVM
svm = LinearSVC()
svm.fit(X_train, y_train)

y_pred_svm = svm.predict(X_test)

# Treino e predição Naive Bayes
nb = MultinomialNB()
nb.fit(X_train, y_train)

y_pred_nb = nb.predict(X_test)

# Treino e predição KNN (K=3)
knn = KNeighborsClassifier(n_neighbors=3, metric='euclidean')
knn.fit(X_train, y_train)

y_pred_knn = knn.predict(X_test)

# Avaliação dos modelos
acc_svm = accuracy_score(y_test, y_pred_svm)
f1_svm = f1_score(y_test, y_pred_svm, pos_label='spam')

acc_nb = accuracy_score(y_test, y_pred_nb)
f1_nb = f1_score(y_test, y_pred_nb, pos_label='spam')

acc_knn = accuracy_score(y_test, y_pred_knn)
f1_knn = f1_score(y_test, y_pred_knn, pos_label='spam')

# Verificação
if acc_svm > acc_nb and acc_svm > acc_knn:
    melhor_modelo = "SVM"

elif acc_nb > acc_svm and acc_nb > acc_knn:
    melhor_modelo = "Naive Bayes"

else:
    melhor_modelo = "KNN"

# Apresentação dos resultados
print("Resultados da classificação com SVM:")
print(f"Acurácia: {acc_svm:.4f}")
print(f"F1 (spam): {f1_svm:.4f}")

print("\nResultados da classificação com Naive Bayes:")
print(f"Acurácia: {acc_nb:.4f}")
print(f"F1 (spam): {f1_nb:.4f}")

print("\nResultados da classificação com KNN:")
print(f"Acurácia: {acc_knn:.4f}")
print(f"F1 (spam): {f1_knn:.4f}")

print(f"\nPorcentagem da base de teste: {len(y_test) / len(y) * 100:.2f}%")
print(f"Melhor modelo: {melhor_modelo}")
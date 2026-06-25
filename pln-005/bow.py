from sklearn.feature_extraction.text import CountVectorizer

corpus = ["gato bonito", "cachorro bonito", "gato e cachorro"]
vectorizer = CountVectorizer

X = vectorizer.fit_transform(corpus)
print(vectorizer.get_feature_names_out())
print(X.toarray())
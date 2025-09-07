#python -m spacy download pt_core_news_sm
import spacy 
nlp = spacy.load('pt_core_news_sm') # Define o idioma português para a ia
doc = nlp("Olá, tudo bem? Estamos aprendendo PLN")

tokens = [token.text for token in doc]
print(tokens)
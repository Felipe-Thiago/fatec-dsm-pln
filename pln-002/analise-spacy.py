import spacy

#!python -m spacy download pt_core_news_sm

#Carregar o modelo em português
nlp = spacy.load("pt_core_news_sm")

texto = "Os gatos dormem no sofá."

doc = nlp(texto)

for token in doc:
  print(f"{token.text:12} | pos: {token.pos_:6} | tag: {token.tag_:6} | explicação: {spacy.explain(token.tag_)}")
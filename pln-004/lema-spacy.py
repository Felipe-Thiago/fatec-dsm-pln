import spacy
nlp = spacy.load("pt_core_news_sm")
frase = "As crianças estavam brincando alegremente no quintal."
doc = nlp(frase)
for token in doc:
  print(f"Token: {token.text:12} | POS: {token.pos_:6} | Lema: {token.lemma_}")
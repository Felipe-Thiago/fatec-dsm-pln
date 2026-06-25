#pip install -U spacy
#python -m spacy download pt_core_news_lg
import spacy
from spacy import displacy

# Carregar modelo de português
nlp = spacy.load("pt_core_news_lg")

texto_noticia = "A Google inaugurou um escritório em São Paulo em 2020."
doc_noticia = nlp(texto_noticia)

# Exibir entidades
print(f"{'ENTIDADE':<20} | {'TIPO':<10}")
print("-"*35)
for ent in doc_noticia.ents:
    print(f"{ent.text:<20} | {ent.label_}")

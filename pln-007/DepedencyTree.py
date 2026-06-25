#pip install -U spacy
#python -m spacy download pt_core_news_sm

import spacy
from spacy import displacy

nlp = spacy.load("pt_core_news_sm")

texto_noticia = "A Google inaugurou um escritório em São Paulo em 2020."
doc_noticia = nlp(texto_noticia)

print("DEPENDÊNCIAS – NOTÍCIA")
for token in doc_noticia:
    print(f"{token.text:<12} | DEP: {token.dep_:<10} | Head: {token.head.text}")
    
# Visualização gráfica da árvore
displacy.render(doc_noticia, style="dep", jupyter=False)
#Lematizador
# Crie um lematizador rudimentar para português que:
# 1.Reconhece algumas terminações comuns (ex: -ando, -ei, -amos)
# 2.Usa um dicionário pequeno de lemas
# 3.Funciona com regras simples e transparentes

# 2) Etapas do lematizador:
# 1.Tokenizar a frase (separar as palavras)
# 2.Verificar se a palavra está no dicionário de lemas
# 3.Se não estiver, aplicar regras simples de remoção de sufixos
# 4.Retornar a forma base (lema)

import spacy
nlp = spacy.load("pt_core_news_sm")
frase = "As crianças estavam brincando alegremente no quintal."
doc = nlp(frase)
for token in doc:
  print(f"Token: {token.text:12} | POS: {token.pos_:6} | Lema: {token.lemma_}")

dicionario = {
   
}
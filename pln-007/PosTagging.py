# Instalar spaCy
#pip install -U spacy

# Baixar o modelo em português
#python -m spacy download pt_core_news_sm

import spacy

# Carregar modelo de português
nlp = spacy.load("pt_core_news_sm")

# Texto de exemplo
texto = "Coé mano, vc ta bem? Eu to suave tbm, cê é loko!!! 😂😂"
# texto = "Qual é o humano que está bem? Eu estou bem também, você é louco! 😂😂"

# Processar o texto
doc = nlp(texto)

print(f"{'TOKEN':<15} | {'LEMMA':<15} | {'POS':<10} | {'DETALHE':<15}")
print("-"*60)

for token in doc:
    print(f"{token.text:<15} | {token.lemma_:<15} | {token.pos_:<10} | {token.tag_:<15}")
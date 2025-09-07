#python -m pip install nltk
#python -m pip install spacy

import nltk
nltk.download('punkt')
from nltk.tokenize import word_tokenize # biblioteca lê a frase e divide em tokens contáveis

texto = "Olá, tudo bem? Estamos aprendendo PLN"

#tokenização
nltk.download('punkt')
nltk.download('punkt_tab')
token = word_tokenize(texto, language='portuguese')
print(token)
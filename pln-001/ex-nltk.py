import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

texto = "Exercício de PLN - utilizando o NLTK..."

token = word_tokenize(texto, language='portuguese')

print(token)
print(len(token))
import nltk
from nltk.stem import RSLPStemmer
nltk.download('rslp')
stemmer = RSLPStemmer()
palavras = ['amando', 'amamos', 'amável', 'bondosamente', 'carinhoso', 'livros']
for palavra in palavras:
  print(f"{palavra} -> {stemmer.stem(palavra)}")
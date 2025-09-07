import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string
nltk.download('punkt_tab')

nltk.download('punkt')
nltk.download('stopwords')
texto3 = "O modelo Transformer é muito poderoso e versátil em tarefas de linguagem natural."
tokens = word_tokenize(texto3.lower())
stopwords_pt = set(stopwords.words('portuguese'))
tokens_filtrados = [
    palavra for palavra in tokens
    if palavra not in stopwords_pt and palavra not in string.punctuation
]

print ("Tokens originais: ")
print(tokens)
print("\nTokens após remoção de stopwords: ")
print(tokens_filtrados)
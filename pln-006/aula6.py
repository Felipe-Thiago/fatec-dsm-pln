from gensim.models import KeyedVectors

# Carregando os modelos
word2vec = KeyedVectors.load_word2vec_format('GoogleNews-vectors-negative300.bin.gz', binary=True)
glove = KeyedVectors.load_word2vec_format('glove.6B.300d.word2vec.txt', binary=False)
fasttext = KeyedVectors.load('cc.en.300.bin')  # modelo binário do FastText

# Função para comparar a similaridade
def comparar_similaridade(p1, p2):
    print(f"\nComparando: {p1} x {p2}")
    print("Word2Vec:", word2vec.similarity(p1, p2))
    print("GloVe   :", glove.similarity(p1, p2))
    print("FastText:", fasttext.similarity(p1, p2))

# Exemplo de Pares
comparar_similaridade("candy", "car")
comparar_similaridade("king", "queen")
comparar_similaridade("banana", "car")

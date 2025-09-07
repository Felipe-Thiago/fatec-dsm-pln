#pip install transformers sentencepiece

#from transformers import T5Tokenizer
# tokenizer = T5Tokenizer.from_pretrained("t5-small")

# texto = "Transformers são impressionantes e versáteis."

# tokens = tokenizer.tokenize(texto)
# input_ids = tokenizer.encode(texto, return_tensors="pt")

# print("Tokens: ")
# print(tokens)
# print("\nIDs: ")
# print(input_ids[0].tolist())
# texto_decodificado = tokenizer.decode(input_ids[0])
# print("\nTexto decodificado: ")
# print(texto_decodificado)


contracoes = {
    "tô": "estou",
    "tá": "está",
    "cê": "você",
    "num": "em um",
    "naum": "não"
}

texto2 = "cê tá bem? eu naum tô legal"
palavras = texto2.split()
texto_expandido = ' '.join(contracoes.get(p, p) for p in palavras)
print(texto_expandido)

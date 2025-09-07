#spacy
import spacy
nlp = spacy.load("pt_core_news_sm")
texto = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec rhoncus in purus vitae bibendum. Proin viverra neque sed enim ornare mattis. Nam eget sodales nibh. Proin eu nisi magna. Phasellus tempus pellentesque felis id mollis. Cras malesuada metus id orci consectetur, mollis semper metus sodales."
doc = nlp(texto)

tokens = [token.text for token in doc]
print(tokens)
print(len(tokens))

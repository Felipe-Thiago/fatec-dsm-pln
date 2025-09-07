from textblob import TextBlob

texto = "Isso eh incrivel e imprecionante!"
correcao = TextBlob(texto).correct()
print(correcao)
# instalação de bibliotecas necessárias
# pip install transformers torch

#importação das bibliotecas
from transformers import pipeline

# modelo bert multilingue para portugues
analizer = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

# vetor de frases
frases = [
    "O produto chegou quebrado e atrasado.",
    "A comida estava deliciosa!",
    "O serviço ao cliente deixou a desejar.",
    "Excelente experiência, superou minhas expectativas!",
    "Gostei do produto, mas não é para tanto.",
]

frases2 = [
    "Uma experiência um tanto diferente, mas agradável.",
    "QUE IRADOO!!!!!!",
    "CURTI MUITO, NEGÓCIO BOM DEMAIS!!!",
    "Se eu fosse esse vendedor, retirava o anúncio agora mesmo.",
    "Se eu fosse esse vendedor, estaria muito rico agora!",

    "Que produto bom pra ser jogado fora!",
    "Esse eu recomendo só para inimigos.",
]

resultados = analizer(frases)
for frase, res in zip(frases, resultados):
    print(f"Frase: {frase}")
    print(f"Sentimento: {res['label']} | Confiança: {res['score']:.2f}")
    print("-"*50)

resultados2 = analizer(frases2)
for frase2, res in zip(frases2, resultados2):
    print(f"Frase: {frase2}")
    print(f"Sentimento: {res['label']} | Confiança: {res['score']:.2f}")
    print("-"*50)
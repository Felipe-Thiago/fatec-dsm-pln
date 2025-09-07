import re
classes = { "o": "artigo (singular, masculino)",
    "os": "artigo (plural, masculino)",
    "a": "artigo (singular, feminino)",
    "as": "artigo (plural, feminino)",
    "menino": "substantivo (singular, masculino)",
    "meninos": "substantivo (plural, masculino)",
    "menina": "substantivo (singular, feminino)",
    "meninas": "substantivo (plural, feminino)",
    "corre": "verbo (singular)",
    "correm": "verbo (plural)",
    "parque": "substantivo (singular, masculino)",
    "floresta": "substantivo (singular, feminino)",
    "no": "preposição + artigo (masculino, singular)",
    "na": "preposição + artigo (feminino, singular)",
 }
frase = input("Digite uma frase: ")
tokens = re.findall(r"\w+|[^\w\s]", frase, re.UNICODE)
analise = [(t, classes.get(t.lower(), "desconhecido")) for t in tokens]
erros = []
# Regra: artigo ↔ substantivo
for i in range(len(tokens)-1):
    p1 = tokens[i].lower()
    p2 = tokens[i+1].lower()
    if p1 in classes and p2 in classes:
        if "artigo" in classes[p1] and "substantivo" in classes[p2]:
            if ("plural" in classes[p1] and "plural" not in classes[p2]) or \
               ("singular" in classes[p1] and "singular" not in classes[p2]):
                erros.append(f"Erro de concordância entre '{tokens[i]}' e '{tokens[i+1]}'")

# Regra: sujeito ↔ verbo (simplificado: primeiro substantivo + primeiro verbo)
sujeito = None
verbo = None
for token in tokens:
    if "substantivo" in classes.get(token.lower(), "") and sujeito is None:
        sujeito = token.lower()
    if "verbo" in classes.get(token.lower(), "") and verbo is None:
        verbo = token.lower()

if sujeito and verbo:
    if ("plural" in classes[sujeito] and "plural" not in classes[verbo]) or \
       ("singular" in classes[sujeito] and "singular" not in classes[verbo]):
        erros.append(f"Erro de concordância: sujeito '{sujeito}' com verbo '{verbo}'")

# 4. Saída
print("\nTokens e classes gramaticais:")
for a in analise:
    print(a)

print("\nErros encontrados:")
if erros:
    for e in erros:
        print("-", e)
else:
    print("Nenhum erro de concordância encontrado!")

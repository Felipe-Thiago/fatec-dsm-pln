#Exercícios
#1. Explique, com suas próprias palavras, o que é análise léxica no contexto de PLN.
#R.: Em PLN, análise léxica se refere ao reconhecimento de um texto (palavra ou conjunto de palavras) com seu significado no contexto em que é aplicado, em acompanhamento com a gramática.

#2. Dada a frase abaixo:
#Os meninos correm no parque.
#a) Faça a tokenização manual (separe em palavras/pontuação)
#R.: "Os", "meninos", "correm", "no", "parque", "."
#b) Identifique a classe gramatical de cada token
#R.:
# "Os" - Artigo (masculino, plural)
# "meninos" - Substantivo (masculino, plural)
# "correm" - Verbo (presente, plural)
# "no" - preposição + artigo (masculino, singular)
# "parque" - substantivo (masculino, singular)
# "." - pontuação

#3. Implemente um programa em Python que:

#a) Leia uma frase digitada pelo usuário
frase = input("Digite uma frase: ")
#print("\n" + frase)

#b) Faça a tokenização da frase
tokens = frase.split()
new_tokens = []
for word in tokens:

  if word.endswith(",") or word.endswith("!") or word.endswith("?") or word.endswith(";") or word.endswith(":") or (word.endswith(".") and not word.endswith("...")):
    ponct = word[-1:]
    token = word[:-1]
    new_tokens.append(token)
    new_tokens.append(ponct)

  elif word.endswith("..."):
    ponct = word[-3:]
    token = word[:-3]
    new_tokens.append(token)
    new_tokens.append(ponct)

  else:
    new_tokens.append(word)

print("\n")
print(new_tokens)

#4. Classifique cada palavra em sua classe gramatical, usando o dicionário simplificado abaixo:
classes = {
  "o": "artigo (singular, masculino)",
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

for token in new_tokens:
  if token in classes:
    print(f"{token:12} | classe gramatical: {classes[token]}")
  else:
    print(f"{token:12} | classe gramatical: não encontrada")


#5. Aplique regras de concordância:

#Artigo <-> Substantivo devem concordar em número e gênero
#Sujeito <-> Verbo devem concordar em número.

#    Exiba:
#    a) A lista de tokens com suas classes gramaticais
#    b) Os erros encontrados

erros = []
print(frase)
for token in new_tokens:
  if(token in classes):
    print(f"{token:12} | classe gramatical: {classes[token]}")
    if token == "o" or token == "os":
      art_gen = "masculino"
    if token == "a" or token == "as":
      art_gen = "feminino"
    if token == "o" or token == "a":
      art_num = "singular"
    if token == "os" or token == "as":
      art_num = "plural"

    if token == "menino" or token == "meninos":
      suj_gen = "masculino"
    if token == "menina" or token == "meninas":
      suj_gen = "feminino"
    if token == "menino" or token == "menina":
      suj_num = "singular"
    if token == "meninos" or token == "meninas":
      suj_num = "plural"

    if token == "corre":
      verb_num = "singular"
    if token == "correm":
      verb_num = "plural"

    if token == "no":
      prep_gen = "masculino"
    if token == "na":
      prep_gen = "feminino"

    if token == "parque":
      subs_gen = "masculino"
    if token == "floresta":
      subs_gen = "feminino"
  else:
    print(f"{token:12} | classe gramatical: não encontrada")

if(art_gen != suj_gen):
  erros.append(f"Artigo não concorda com substantivo em gênero - ({art_gen}/{suj_gen})")
if(art_num != suj_num):
  erros.append(f"Artigo não concorda com substantivo em número - ({art_num}/{suj_num})")
if(suj_num != verb_num):
  erros.append(f"Sujeito não concorda com verbo em número - ({suj_num}/{verb_num})")
if(prep_gen != subs_gen):
  erros.append(f"Preposição + artigo não concorda com substantivo em gênero - ({prep_gen}/{subs_gen})")
print("\nErros: ")
for erro in erros:
  print(erro)
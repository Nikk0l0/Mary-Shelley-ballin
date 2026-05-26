import requests 

def scarica_pagina(url):
    """
    Scarica il contenuto di una pagina web.
    url : stringa con l'URL da scaricare
    """
    risposta = requests.get(url)
    if risposta.status_code == 200:
        testo = risposta.text
        testo = testo.lower()
        testo = testo.split()

        cleanse = []

        for p in testo:
            neu = ""

            for c in p:
                if c.isalnum():
                    neu += c
            
            if neu != "":
                cleanse.append(neu)


        return cleanse
    else:
        return f"Errore: codice {risposta.status_code}"

def parole_uniche(testo):

    #for i in range(len(testo)):
    #    if testo[i] in string.punctuation:
    #        testo[i] = ' '
    #        print("a")

    uni = set(testo)
    acc = 0

    for w in uni:
        acc += 1 
    return acc

def dieci(testo):
    freq = dict()

    for w in testo:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1

    for a, n in sorted(freq.items(), key = lambda x: x[1], reverse = True)[:10]:
        print(a, n)
        #return (a, n)
    
def main():
    url = "https://www.gutenberg.org/cache/epub/84/pg84.txt"
    contenuto = scarica_pagina(url)
    #print(contenuto)
    uni = parole_uniche(contenuto)
    print(uni)
    dieci(contenuto)

if __name__ == "__main__":
    main()
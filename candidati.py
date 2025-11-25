partito1 = {
"nome": "paritto di schio"
"candidato": [{"nome": "Tizio", "voti":0 }]
}


partito2 = {
"nome": "paritto di valdagno"
"candidato": [{"nome": "Tizio", "voti":0 }]
}


partito3 = {
"nome": "paritto di breganze"
"candidato": [{"nome": "ciao", "voti":0 }]
}

liste = [partito1,parito2,partito3]

#poter aggiungere una lista e un candidato concludendo vedere il risultato

#funzione che quando venga chiamata possa agg una nuova lista candidato con il nome

def aggiungi_partito(nome_partito: str):

nuovo_partito = {
"nome": nome_partito,
"candidati" : [] #quare vuote rapp una lista vuota cosi da poterci aggiungere valori
liste.append(nuovo_partito) #append
}


#funzione per aggiungere nuovo candidato

def aggiungi_candidato (nome_candidato: str,nome_partito: str):
# liste, nome_candidato, nome_partito
nuovo_candidtato = {
"nome": nome_candidato,
"voti": 0
}

for pos in range (len(liste))
if liste[pos]["nome"] == nome_partito:
liste[pos]["candidati"].append(nuovo_candidato)
break


#possibilita di poter votare un candidato

def vota_candidato(nome_partito: str, nome_candidato: str):
    for pos in range (len(liste)):
        if liste[pos]["nome"] == nome_partito:
            for pos2 in range (len(liste[pos]["candidati"])):
                if liste[pos]["candidati"] [pos2] == nome_candidato:
                    liste[pos]["candidati"][pos2]["voti"] += 1
                    break


aggiungi_partito("partito di schio")
aggiungi_candidato("mario", "partito di schio")
print (liste)

def leggi_exchange(nome_file):
    infile = open(nome_file, 'r', encoding='utf-8')

    lista_exchange = []
    for line in infile:
        line = line.rstrip()
        campo = line.split()
        exchange = {'codice': campo[0],
                    'prezzo_unità': float(campo[1])}
        lista_exchange.append(exchange)

    infile.close()
    return lista_exchange


def leggi_iphone(nome_file):
    infile = open(nome_file, 'r', encoding='utf-8')

    lista_prezzo = []
    for line in infile:
        line = line.rstrip()
        campo = line.split(';')
        prezzo_prodotto = {'paese': campo[0],
                           'codice': campo[1],
                           'prezzo': int(campo[2])}
        lista_prezzo.append(prezzo_prodotto)

    infile.close()
    return lista_prezzo


def trova_prezzo_euro(l_exchange, l_prezzo):
    lista_prezzi_nazioni = []
    for exchange in l_exchange:
        for prezzo in l_prezzo:
            if exchange['codice'] == prezzo['codice']:
                prezzi_nazioni = {'paese': prezzo['paese'],
                                  'prezzo': exchange['prezzo_unità'] * prezzo['prezzo']}
                lista_prezzi_nazioni.append(prezzi_nazioni)

    return lista_prezzi_nazioni


def trova_prezzo_minimo(l_prezzi):
    min = 1000000
    for prezzo in l_prezzi:
        if prezzo['prezzo'] < min:
            min = prezzo['prezzo']

    for prezzo in l_prezzi:
        if min == prezzo['prezzo']:
            print(f"\nIl paese dove il prodotto costa meno è: {prezzo['paese']}")
            print(f"Prezzo in Euro: {min:.2f} £")


def main():
    nome = input("inserisci il nome del File: ")
    # nome = "iphone13mini.txt"
    try:
        lista_exchange = leggi_exchange("exchange.txt")
        lista_prezzo = leggi_iphone(nome)
    except FileNotFoundError:
        print("File non trovato\n")
        nome = input("inserisci il nome del File: ")
        lista_prezzo = leggi_iphone(nome)

    lista_prezzi_nazioni = trova_prezzo_euro(lista_exchange, lista_prezzo)

    trova_prezzo_minimo(lista_prezzi_nazioni)


main()

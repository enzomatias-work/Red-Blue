import csv, random, datetime
r = random.Random(7)
contas = ["ACC-1102","ACC-2210","ACC-3308","ACC-4471","ACC-5520","ACC-6634","ACC-7719","ACC-8803"]
ini = datetime.date(2026, 10, 1)
linhas = []
# movimentos normais
for _ in range(260):
    c = r.choice(contas)
    d = ini + datetime.timedelta(days=r.randint(0, 40))
    t = r.choice(["deposito_numerario","transferencia_recebida","transferencia_enviada","levantamento"])
    m = round(r.uniform(40, 3500), 2)
    cp = r.choice(["Ginasio Central","Loja de Equipamento","Federacao Boxe","Particular","Patrocinador"])
    linhas.append((d, c, t, m, cp))
# engano 1: um deposito grande mas unico e legitimo
linhas.append((ini+datetime.timedelta(days=12), "ACC-2210", "transferencia_recebida", 15000.00, "Organizacao do Combate"))
# engano 2: muitos depositos pequenos (venda de bilhetes), longe do limite
for i in range(14):
    linhas.append((ini+datetime.timedelta(days=20+i%5), "ACC-3308", "deposito_numerario", round(r.uniform(300, 900), 2), "Bilheteira"))
# alvo: depositos logo abaixo de 10000 em poucos dias + transferencia para o estrangeiro
for i in range(9):
    linhas.append((ini+datetime.timedelta(days=30+i//3), "ACC-4471", "deposito_numerario", round(r.uniform(9000, 9900), 2), "Numerario balcao"))
linhas.append((ini+datetime.timedelta(days=34), "ACC-4471", "transferencia_enviada", 82000.00, "Conta no estrangeiro (Ilhas Cayman)"))
linhas.sort()
with open("site/movimentos.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["data","conta","tipo","montante_eur","contraparte"])
    for d, c, t, m, cp in linhas:
        w.writerow([d.isoformat(), c, t, f"{m:.2f}", cp])
print(len(linhas), "movimentos")

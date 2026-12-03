import random, datetime
r = random.Random(11)
hosts = ["PC-RECEPCAO","PC-TREINADOR","PC-SECRETARIA","PC-ARBITRO","SRV-FICHEIROS"]
users = {"PC-RECEPCAO":"ana.rececao","PC-TREINADOR":"rui.treinador","PC-SECRETARIA":"marta.secretaria","PC-ARBITRO":"joao.arbitro","SRV-FICHEIROS":"svc.backup"}
base = datetime.datetime(2026, 11, 20, 22, 0, 0)
ev = []
def add(t, h, nivel, msg): ev.append((t, h, nivel, msg))
# eventos normais
normais = ["Inicio de sessao do utilizador {u}","Fim de sessao do utilizador {u}","Servico de atualizacoes executado","Ficheiro aberto: torneios/{f}.xlsx","Impressao enviada: {f}.pdf","Copia de seguranca concluida"]
for _ in range(150):
    h = r.choice(hosts)
    t = base + datetime.timedelta(minutes=r.randint(0, 420), seconds=r.randint(0, 59))
    add(t, h, "INFO", r.choice(normais).format(u=users[h], f=r.choice(["ranking","calendario","inscricoes","arbitragem"])))
# engano: antivirus bloqueia no PC-TREINADOR, sem encriptacao
add(base+datetime.timedelta(hours=4, minutes=40), "PC-TREINADOR", "WARN", "Antivirus: transferencia bloqueada para 198.51.100.77 (script suspeito)")
add(base+datetime.timedelta(hours=4, minutes=41), "PC-TREINADOR", "INFO", "Antivirus: ameaca em quarentena, nenhum ficheiro alterado")
# ataque real: PC-SECRETARIA
t0 = base + datetime.timedelta(hours=5, minutes=12)
add(t0, "PC-SECRETARIA", "INFO", "Anexo aberto por marta.secretaria: Convite_Torneio_Final.docm")
add(t0+datetime.timedelta(seconds=20), "PC-SECRETARIA", "WARN", "PowerShell iniciado com comando codificado")
add(t0+datetime.timedelta(seconds=35), "PC-SECRETARIA", "WARN", "Ligacao de saida para 198.51.100.77:443")
for i in range(40):
    add(t0+datetime.timedelta(minutes=1, seconds=i*2), "PC-SECRETARIA", "ALERT", f"Ficheiro renomeado: torneios/ficha_{i:03d}.docx -> ficha_{i:03d}.docx.xmate")
add(t0+datetime.timedelta(minutes=3), "PC-SECRETARIA", "ALERT", "Criado LEIA-ME_RESGATE.txt no ambiente de trabalho")
# propagacao ao servidor, mais tarde
t1 = t0 + datetime.timedelta(minutes=8)
for i in range(30):
    add(t1+datetime.timedelta(seconds=i*3), "SRV-FICHEIROS", "ALERT", f"Ficheiro renomeado: partilha/torneio_{i:03d}.xlsx -> torneio_{i:03d}.xlsx.xmate")
ev.sort()
with open("site/eventos.log", "w") as f:
    for t, h, n, m in ev:
        f.write(f"{t:%Y-%m-%d %H:%M:%S} {h} {n} {m}\n")
print(len(ev), "eventos")

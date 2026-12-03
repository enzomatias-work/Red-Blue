import random, datetime
r = random.Random(23)
base = datetime.datetime(2026, 11, 25, 6, 0, 0)
normais = ["203.0.113.%d" % i for i in range(10, 40)]
iocs = ["198.51.100.23", "198.51.100.77", "192.0.2.9", "192.0.2.140"]
caminhos = ["/", "/noticias", "/contactos", "/comunicados", "/imagens/logo.png", "/favicon.ico"]
uas = ["Mozilla/5.0 (X11; Linux x86_64) Firefox/120.0", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/119.0", "Mozilla/5.0 (Macintosh) Safari/605.1"]
linhas = []
def add(t, ip, metodo, path, st, size, ua):
    linhas.append((t, f'{ip} - - [{t:%d/%b/%Y:%H:%M:%S} +0000] "{metodo} {path} HTTP/1.1" {st} {size} "-" "{ua}"'))
for _ in range(380):
    t = base + datetime.timedelta(seconds=r.randint(0, 36000))
    add(t, r.choice(normais), "GET", r.choice(caminhos), 200, r.randint(800, 9000), r.choice(uas))
# engano: IOCs que so foram bloqueados
t = base + datetime.timedelta(hours=3, minutes=10)
for i, p in enumerate(["/admin", "/intranet/", "/intranet/ordem-01.txt", "/backup.zip"]):
    add(t + datetime.timedelta(seconds=i*4), "198.51.100.23", "GET", p, r.choice([403, 404]), 153, "sqlmap/1.7")
for i, p in enumerate(["/wp-login.php", "/intranet/", "/.git/config"]):
    add(t + datetime.timedelta(minutes=40, seconds=i*5), "192.0.2.9", "GET", p, 404, 153, "Nikto/2.5.0")
# engano: IOC que so abriu a pagina publica
add(base + datetime.timedelta(hours=5), "198.51.100.77", "GET", "/", 200, 4210, "Mozilla/5.0 (X11; Linux x86_64) Firefox/120.0")
add(base + datetime.timedelta(hours=5, seconds=9), "198.51.100.77", "GET", "/noticias", 200, 3012, "Mozilla/5.0 (X11; Linux x86_64) Firefox/120.0")
# atacante real
t = base + datetime.timedelta(hours=7, minutes=2)
add(t, "192.0.2.140", "GET", "/intranet/", 401, 188, "python-requests/2.31")
add(t + datetime.timedelta(seconds=6), "192.0.2.140", "POST", "/intranet/login", 200, 512, "python-requests/2.31")
add(t + datetime.timedelta(seconds=12), "192.0.2.140", "GET", "/intranet/ordem-17.txt", 200, 312, "python-requests/2.31")
linhas.sort()
with open("site/access.log", "w") as f:
    for _, l in linhas: f.write(l + "\n")
with open("site/iocs.txt", "w") as f:
    f.write("\n".join(iocs) + "\n")
print(len(linhas), "linhas")

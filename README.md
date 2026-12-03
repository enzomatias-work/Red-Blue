# RedBlue Lab
## Projeto Final CTeSP em Cibersegurança

RedBlue Lab é uma plataforma CTF com deteção de intrusões, alojada no Azure. Os participantes atacam 8 desafios isolados em Docker, e o Suricata deteta esses ataques.

![Arquitetura](docs/arquitetura(1).png)

### Arquitetura
- Uma máquina virtual Ubuntu 24.04 no Azure, numa só sub-rede.
- Acesso por HTTPS, com uma firewall (NSG) que só aceita IPs autorizados.
- SSH só com chave e só a partir do IP do administrador.
- CTFd (ranking e flags), 8 desafios em contentores Docker (portas 8001 a 8008) e Suricata com painel de alertas.
- Os contentores dos desafios não têm acesso à Internet nem ao anfitrião.

### Desafios
Cada desafio tem uma história de futebol, boxe ou xadrez. A dificuldade sobe ao mesmo ritmo dos pontos.

| # | Desafio | Tema | Dificuldade | Pontos | Porta |
|---|---|---|---|---|---|
| 1 | Cartão Amarelo | Forense | Muito fácil | 50 | 8001 |
| 2 | Acesso ao Balneário | SQL Injection | Fácil | 100 | 8002 |
| 3 | Convite Falso | Engenharia social | Fácil | 100 | 8003 |
| 4 | Transferência Suspeita | Fraude | Média | 150 | 8004 |
| 5 | Captura da Pesagem | Análise de tráfego | Média | 150 | 8005 |
| 6 | Bolsa do Combate | AML | Difícil | 200 | 8006 |
| 7 | Xeque-Mate | Ransomware | Difícil | 200 | 8007 |
| 8 | Gambito do Rei | Cyberwarfare | Muito difícil | 250 | 8008 |

### Estrutura do repositório
- `docs/`: requisitos, soluções, arquitetura e evidências.
- `src/desafios/`: os 8 desafios em Docker.
- `src/terraform/`: laboratório como código (a fazer).
- `config/suricata/`: regras do Suricata (a fazer).
- `config/nginx/`: configuração HTTPS.
- `tests/`: testes e resultados.

### Como correr os desafios
Precisa de Docker e Docker Compose. Em cada pasta de `src/desafios/`:

```bash
cd src/desafios/05-pesagem
docker compose up -d
```

Os desafios 6 a 8 geram os dados com `python3 gerar.py`, e o 1 com `bash gerar.sh`, antes de arrancar. O CTFd corre à parte, também em Docker Compose.

### Segurança
- Todos os dados dos desafios são fictícios.
- Os desafios são vulneráveis de propósito: só se atacam dentro do laboratório.
- Nunca se guardam palavras-passe reais, chaves ou tokens neste repositório.

### Estado do projeto
Sprint 1 concluído: CTFd e os 8 desafios a funcionar. A seguir: VM e firewall no Azure, Suricata com 5 regras próprias e Terraform.

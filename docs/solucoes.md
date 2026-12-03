# Soluções dos desafios (RedBlue Lab)

Documento de uso interno. As flags são de teste. Os dados dos desafios são fictícios.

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

## 1. Cartão Amarelo (50 pontos)
Flag: `RBLAB{pele_tres_camadas}`

O `pele.bin` tem lixo binário e uma linha `MENSAGEM_SECRETA:` com a flag em três camadas (ROT13, depois hexadecimal, depois Base64).

```bash
strings pele.bin | grep MENSAGEM_SECRETA
# copiar o texto depois dos dois pontos
echo 'TEXTO' | base64 -d | xxd -r -p | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

## 2. Acesso ao Balneário (100 pontos)
Flag: `RBLAB{balneario_sql_injection}`

O login junta o texto escrito na consulta SQL. Escrever `admin' --` no utilizador (e qualquer coisa na palavra-passe) ignora a verificação da palavra-passe e entra como administrador.
Correção: usar consultas parametrizadas.

## 3. Convite Falso (100 pontos)
Flag: `RBLAB{203.0.113.45}`

Abrir `email-suspeito.eml` e ler a linha `Received:`: o IP do servidor de origem é 203.0.113.45.
Sinais de phishing: SPF e DMARC falhados, `Reply-To` diferente do remetente, domínio com zero no lugar de "o" (`atlantic0-fc`), link que mostra um endereço e leva a outro, urgência.

## 4. Transferência Suspeita (150 pontos)
Flag: `RBLAB{PT50999900020000777788884}` (IBAN sem espaços)

O `email-2.eml` é o falso: domínio com hífen (`atletico-rio-verde`), SPF e DMARC falhados, `Reply-To` estranho, pede alteração de IBAN com urgência e sem confirmação por telefone. O IBAN fraudulento está no corpo desse email.

## 5. Captura da Pesagem (150 pontos)
Flag: `RBLAB{pesagem_sem_cifra}`

Abrir `pesagem.pcap` no Wireshark. Filtro `http.request.method == "POST"`, depois Follow, TCP Stream. O campo `codigo=` tem a flag. O pedido foi enviado por HTTP sem cifra.

## 6. Bolsa do Combate (200 pontos)
Flag: `RBLAB{ACC-4471}`

Técnica: structuring (depósitos logo abaixo de 10 000 EUR).

```bash
awk -F, '$3=="deposito_numerario" && $4>=9000 && $4<10000' movimentos.csv
```
Só a conta ACC-4471 aparece (nove depósitos), seguida de uma transferência de 82 000 EUR para o estrangeiro. As contas ACC-2210 (um depósito grande e único) e ACC-3308 (depósitos pequenos de bilheteira) são enganos.

## 7. Xeque-Mate (200 pontos)
Flag: `RBLAB{PC-SECRETARIA}`

```bash
grep xmate eventos.log | head -1
```
A primeira máquina com ficheiros `.xmate` é a PC-SECRETARIA (anexo `.docm`, PowerShell codificado, ligação a 198.51.100.77). O PC-TREINADOR é engano: o antivírus bloqueou o ataque.

## 8. Gambito do Rei (250 pontos)
Flag: `RBLAB{REI-NEGRO}`

```bash
grep -F -f iocs.txt access.log | grep intranet | grep '" 200 '
curl http://IP:8008/intranet/ordem-17.txt
```
O IP 192.0.2.140 entrou na intranet e leu `ordem-17.txt`, que indica a operação REI-NEGRO. Os outros IPs da lista só foram bloqueados (403 e 404) ou abriram a página pública.

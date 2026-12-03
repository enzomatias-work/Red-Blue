# Requisitos (RedBlue Lab)

## Objetivo
Plataforma CTF com 8 desafios em Docker e deteção de intrusões (Suricata), alojada no Azure, para formação de alunos e formadores.

## Requisitos funcionais (histórias de utilizador)

| ID | História | MoSCoW |
|---|---|---|
| US01 | Como participante, quero autenticar-me na plataforma CTFd. | Must |
| US02 | Como participante, quero submeter flags e ver o ranking. | Must |
| US03 | Como participante, quero aceder ao laboratório por HTTPS, só a partir de IPs autorizados. | Must |
| US04 | Como formador, quero 8 desafios isolados em contentores, com reinício automático, por ordem de dificuldade. | Must |
| US05 | Como formador, quero um painel com os alertas do Suricata. | Must |
| US06 | Como formador, quero pelo menos 5 regras de deteção próprias, testadas. | Must |
| US07 | Como administrador, quero SSH só por chave e só a partir do meu IP. | Must |
| US08 | Como administrador, quero criar e destruir o laboratório por código (Terraform). | Should |
| US09 | Como administrador, quero regras, configuração e desafios versionados, com hash dos ficheiros. | Should |
| US10 | Como participante, quero dicas progressivas e, no fim, a explicação da solução. | Should |
| US11 | Como aluno do projeto, quero uma sessão de teste com utilizadores reais. | Should |
| US12 | Como administrador, quero espelhamento de tráfego dedicado para o sensor. | Could |

Fora do âmbito (Won't): honeypots, resposta automática a incidentes (SOAR) e várias clouds em simultâneo.

## Requisitos não funcionais
- **Confidencialidade:** HTTPS, firewall (NSG) com lista de IPs autorizados, SSH só com chave, contentores sem acesso à Internet nem ao anfitrião, dados fictícios.
- **Integridade:** regras, configuração e infraestrutura em Git; hash dos ficheiros dos desafios; flags e pontuações protegidas.
- **Disponibilidade:** reinício automático dos contentores; deteção em modo passivo (se falhar, o CTF continua); laboratório recriável a partir de código.
- **Segurança de dados:** nunca se guardam palavras-passe reais, chaves ou tokens no repositório.

## Critérios de aceitação
1. Um IP não autorizado não consegue aceder; um IP autorizado entra e submete flags.
2. Os 8 desafios são resolvidos numa sessão de teste; um contentor parado volta a funcionar em menos de 1 minuto.
3. Cada uma das 5 regras do Suricata gera um alerta com um ataque simulado (sqlmap, Nmap, Hydra, Gobuster), com a taxa de falsos positivos medida.
4. O alerta aparece no painel em menos de 1 minuto após o ataque.
5. O laboratório é recriado do zero seguindo o guia e o código versionado.

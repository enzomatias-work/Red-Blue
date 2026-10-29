#!/bin/bash
FLAG='RBLAB{pele_tres_camadas}'
CAMADA=$(echo -n "$FLAG" | tr 'A-Za-z' 'N-ZA-Mn-za-m' | xxd -p | tr -d '\n' | base64 -w0)
{
  head -c 300 /dev/urandom
  echo
  echo "MENSAGEM_SECRETA: $CAMADA"
  echo
  head -c 300 /dev/urandom
} > site/pele.bin

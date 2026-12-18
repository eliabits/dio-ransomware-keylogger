# Ransomware Simulado com Python

## Objetivo

Demonstrar, em ambiente controlado, o funcionamento
da criptografia e descriptografia de arquivos,
utilizando a biblioteca Cryptography (Fernet).

## Tecnologias

- Python 3
- Cryptography
- Kali Linux

## Arquivos do projeto

- criptografar.py: realiza a criptografia dos arquivos.
- descriptografar.py: recupera os arquivos.
- mensagem_resgate.txt: mensagem demonstrativa.

## Testes realizados

Foram criados três arquivos fictícios:

- documento.txt
- relatorio.txt
- anotacoes.txt

Os arquivos foram criptografados utilizando Fernet.
Posteriormente, foram recuperados utilizando a chave
criptográfica local.

A integridade foi verificada utilizando o comando diff.

Os três testes terminaram sem apresentar diferenças.

## Segurança

- Utilização exclusiva de arquivos fictícios.
- Preservação dos arquivos originais.
- Chave armazenada localmente.
- Nenhuma transmissão externa de dados.

## Conclusão

O experimento demonstrou como a criptografia pode
ser utilizada para impedir o acesso aos arquivos
sem a chave correspondente.

Também demonstrou a importância de manter backups
e proteger as chaves criptográficas.



# Simulação de Ransomware e Keylogger com Python

Projeto desenvolvido como desafio prático da DIO, com o objetivo de estudar o funcionamento de ameaças digitais e compreender medidas de prevenção, recuperação e defesa cibernética.

## Objetivos

- Compreender o funcionamento de um ransomware.
- Estudar o conceito de keylogger.
- Praticar programação utilizando Python.
- Aplicar criptografia com a biblioteca Fernet.
- Conhecer medidas de prevenção e defesa cibernética.

## Tecnologias utilizadas

- Python 3.14
- Kali Linux
- Cryptography (Fernet)
- Git e GitHub

## Estrutura do projeto

```text
dio-ransomware-keylogger/
├── ransomware/
│   ├── criptografar.py
│   ├── descriptografar.py
│   ├── mensagem_resgate.txt
│   └── README.md
├── keylogger/
│   └── captura_simulada.py
├── defesa/
│   └── medidas_protecao.md
├── testes/
│   └── arquivos_teste/
├── images/
├── requirements.txt
└── README.md
```

## 1. Ransomware simulado

Implementação de uma simulação de criptografia e descriptografia de arquivos fictícios utilizando a biblioteca Fernet.

Os arquivos originais são preservados durante os experimentos. A recuperação dos arquivos foi validada utilizando o comando `diff`, confirmando que os conteúdos restaurados são idênticos aos originais.

## 2. Keylogger simulado

Implementação de um programa que registra entradas voluntariamente digitadas pelo usuário no terminal.

Os registros são armazenados localmente em um arquivo TXT, acompanhados de data e horário.

**Importante:** não existe monitoramento global do teclado, captura oculta ou envio automático de informações.

## 3. Medidas de defesa

Foram estudadas estratégias de proteção contra ameaças digitais:

- Antivírus.
- Firewall.
- Sandbox.
- Backups.
- Atualizações de segurança.
- Autenticação multifator.
- Conscientização dos usuários.

Consulte: [Medidas de Defesa](defesa/medidas_protecao.md).

## 4. Instalação e execução

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
cd dio-ransomware-keylogger
```

Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as simulações a partir da pasta principal do projeto:

**Criptografia:**

```bash
python ransomware/criptografar.py
```

**Descriptografia:**

```bash
python ransomware/descriptografar.py
```

**Keylogger simulado:**

```bash
python keylogger/captura_simulada.py
```

## 5. Ambiente de testes

Todos os experimentos foram realizados em ambiente controlado utilizando Kali Linux e Python, com arquivos fictícios criados exclusivamente para os testes.

A chave criptográfica, os registros locais e os arquivos gerados durante os experimentos não devem ser publicados no repositório.

## 6. Aprendizados

O desenvolvimento deste projeto permitiu compreender como a criptografia pode ser utilizada em ataques de ransomware e como programas podem registrar informações digitadas.

Também foi possível praticar Python, utilizar a biblioteca Fernet, validar a recuperação de arquivos e estudar medidas de prevenção e proteção de dados.

## Aviso de segurança

Projeto exclusivamente educacional, desenvolvido em ambiente controlado.

Não deve ser utilizado para monitoramento de terceiros, acesso não autorizado ou execução de atividades maliciosas.

## Autor

**Eliabe Rafael**

Estudante de Análise e Desenvolvimento de Sistemas, com interesse em Segurança da Informação e Cibersegurança.

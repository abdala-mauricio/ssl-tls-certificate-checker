# SSL/TLS Certificate Checker

Ferramenta desenvolvida em Python para consultar e analisar certificados digitais SSL/TLS de servidores, permitindo verificar informações da conexão segura e identificar dados importantes do certificado.

## Objetivo

Analisar conexões HTTPS e obter informações sobre certificados digitais, incluindo identificação do titular, emissor, nomes alternativos e período de validade.

## Funcionalidades

- Validação de domínios e endereços IP (IPv4 e IPv6).
- Consulta de endereços IP por meio de DNS.
- Estabelecimento de conexão TCP na porta 443.
- Identificação da versão do protocolo TLS.
- Validação do certificado e do domínio.
- Extração das informações do titular e emissor.
- Identificação dos nomes alternativos do certificado (SAN).
- Verificação do período de validade e dias restantes.
- Identificação de certificados expirados ou próximos do vencimento.
- Tratamento de erros de conexão e timeout.
- Geração de relatório organizado com os resultados da análise.

## Tecnologias utilizadas

- Python 3
- Socket
- SSL
- IPaddress
- Regular Expressions (re)
- Datetime

## Como executar

Clone o repositório:

```bash
git clone https://github.com/abdala-mauricio/ssl-tls-certificate-checker.git
```

Entre na pasta do projeto:

```bash
cd ssl-tls-certificate-checker
```

Execute o programa:

```bash
python certificado_ssl.py
```

Informe o domínio ou endereço IP que deseja analisar.

## Exemplo de análise

Domínio utilizado: github.com

Informações obtidas:
- Endereço IP do servidor.
- Versão TLS utilizada.
- Titular e emissor do certificado.
- Nomes alternativos (SAN).
- Período de validade.
- Situação atual do certificado.

## Objetivo de aprendizado

Projeto prático desenvolvido durante meus estudos em Tecnologia em Segurança Cibernética, com foco em programação Python, redes de computadores, protocolos de comunicação e segurança de conexões HTTPS.

O desenvolvimento também permite praticar validação de dados, resolução DNS, conexões TCP, tratamento de exceções e análise de certificados digitais.

## Demonstração

Exemplo de relatório gerado pela ferramenta durante a análise de um certificado SSL/TLS.

![Exemplo de relatório SSL/TLS](exemplo-relatorio.png)

# SSL/TLS Certificate Checker

Projeto desenvolvido em Python para consultar e analisar certificados digitais SSL/TLS de servidores.

## Objetivo

Verificar informações de segurança de um domínio, incluindo dados do certificado, versão TLS e período de validade.

## Funcionalidades

- Consulta do endereço IP do domínio.
- Conexão com o servidor pela porta 443.
- Identificação da versão TLS.
- Consulta do titular e emissor do certificado.
- Verificação do período de validade.
- Exibição de um relatório organizado.

## Tecnologias utilizadas

- Python 3
- Socket
- SSL
- Datetime

## Como executar

```bash
python certificado_ssl.py
```

## Exemplo de teste

Domínio utilizado: google.com

Resultado: certificado válido e conexão utilizando TLS 1.3.

## Objetivo de aprendizado

Projeto prático desenvolvido durante meus estudos em Tecnologia em Segurança Cibernética, com foco em Python, redes e segurança de conexões HTTPS.

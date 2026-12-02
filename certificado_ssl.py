import socket
import ssl
import sys
import re
import ipaddress
from datetime import datetime, timezone

def validar_dominio(site):
    try:
        ipaddress.ip_address(site)
        return
    
    except ValueError:
        pass


    padrao = (
        r"^(?=.{1,253}$)(?:[a-zA-Z0-9]"
        r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
        r"[a-zA-Z]{2,}$"
    )

    if not re.match(padrao, site):
        print("Erro: O formato do domínio informado é inválido.")
        sys.exit()

def consultar_dns(site):
    try:
        return str(ipaddress.ip_address(site))
    except ValueError:
        pass

    try:
        ip = socket.gethostbyname(site)
        return ip

    except socket.gaierror:
        print("Erro: Não foi possível localizar o domínio informado.")
        sys.exit()

def conectar_servidor(site, porta):
    try:
        conexao = socket.create_connection((site, porta), timeout=5)
        return conexao

    except socket.timeout:
        print("Erro: Tempo limite de conexão excedido.")
        sys.exit()

    except OSError as erro:
        print("Erro: Não foi possível estabelecer conexão com o servidor.")
        print("Detalhes:", erro)
        sys.exit()

def estabelecer_tls(conexao, contexto, site):
    try:
        conexao_segura = contexto.wrap_socket(conexao, server_hostname=site)
        return conexao_segura

    except ssl.SSLCertVerificationError:
        print("Erro: Não foi possível validar o certificado do domínio.")
        conexao.close()
        sys.exit()

    except ssl.SSLError:
        print("Erro: Não foi possível estabelecer uma conexão TLS segura.")
        conexao.close()
        sys.exit()

import socket
import ssl
import sys
from datetime import datetime, timezone


def extrair_informacoes_certificado(certificado):
    titular = certificado["subject"][0][0][1]
    emissor = certificado["issuer"][1][0][1]

    nomes_alternativos = certificado.get("subjectAltName", [])

    return titular, emissor, nomes_alternativos

def verificar_validade_certificado(certificado):
    agora = datetime.now(timezone.utc)
    inicio_validade = datetime.strptime(certificado["notBefore"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    vencimento = datetime.strptime(certificado["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    dias_restantes = (vencimento - agora).days
    if agora < inicio_validade:
        situacao = "Ainda Não Válido"
    elif agora > vencimento:
        situacao = "Expirado"
    elif dias_restantes <= 30:
        situacao = "Próximo do Vencimento"
    else:
        situacao = "Válido"
    return agora, inicio_validade, dias_restantes, vencimento, situacao

def exibir_relatorio(site, porta, ip, conexao_segura, titular, emissor, nomes_alternativos, agora, inicio_validade, dias_restantes, vencimento, situacao):

    print("\n=== Relatório SSL/TLS ===")
    print("\n--- Identificação do Site ---")
    print("Site:", site)
    print("Porta:", porta)
    print("Endereço IP:", ip)
    print("\n--- Informações de Segurança ---")
    print("Conexão Estabelecida com Sucesso")
    print("Versão TLS:", conexao_segura.version())
    print("Validação do Certificado e Domínio: Aprovada")
    print("Titular:", titular)
    print("Emissor:", emissor)
    print("Nomes Alternativos (SAN):")

    if nomes_alternativos:
        for tipo, nome in nomes_alternativos:
            print(f" {tipo}: {nome}")
    else:
        print("Nenhum nome alternativo encontrado.")
    print("\n--- Validade do Certificado ---")
    print("Data Atual:", agora.strftime("%d/%m/%Y %H:%M:%S"))
    print("Início da Validade:", inicio_validade.strftime("%d/%m/%Y"))
    print("Dias Restantes:", dias_restantes)
    print("Vencimento:", vencimento.strftime("%d/%m/%Y"))
    print("Situação:", situacao)

site = input("Digite o domínio que deseja analisar: ").strip().lower()
if not site:
    print("Erro: Você precisa informar um domínio.")
    sys.exit()

validar_dominio(site)
ip = consultar_dns(site)


porta = 443
conexao = conectar_servidor(site, porta)
contexto = ssl.create_default_context()
conexao_segura = estabelecer_tls(conexao, contexto, site)
try:
    certificado = conexao_segura.getpeercert()

    titular, emissor, nomes_alternativos = extrair_informacoes_certificado(certificado)

    agora, inicio_validade, dias_restantes, vencimento, situacao = verificar_validade_certificado(certificado)
    exibir_relatorio(site, porta, ip, conexao_segura, titular, emissor, nomes_alternativos, agora, inicio_validade, dias_restantes, vencimento, situacao)

    #print(certificado)

except (KeyError, IndexError, ValueError) as erro:
    print("Erro ao analisar o certificado:", erro)
finally:
    conexao_segura.close()
#print("Certificado Recebido com Sucesso!")

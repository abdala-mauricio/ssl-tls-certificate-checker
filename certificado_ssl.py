import socket
import ssl
from datetime import datetime, timezone
site = "google.com"
porta = 443
contexto = ssl.create_default_context()
ip = socket.gethostbyname(site)

print("\n=== Relatório SSL/TLS ===")
print("\n--- Identificação do Site ---")
print("Site:", site)
print("Porta:", porta)
print("Endereco IP:", ip)

conexao = socket.create_connection((site, porta))
print("Conexão Estabelecida com Sucesso")
conexao_segura = contexto.wrap_socket(conexao, server_hostname=site)
print("\n--- Informações de Segurança ---")
print("Versão TLS:", conexao_segura.version())
certificado = conexao_segura.getpeercert()
titular = certificado["subject"][0][0][1]
print("Titular:", titular)
emissor = certificado["issuer"][1][0][1]
print("Emissor:", emissor)
agora = datetime.now(timezone.utc)
print("\n--- Validade do Certificado ---")
print("Data Atual:", agora.strftime("%d/%m/%Y %H:%M:%S"))

inicio_validade = datetime.strptime(certificado["notBefore"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
print("Início_Validade:", inicio_validade)
vencimento = datetime.strptime(certificado["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
print("Vencimento:", vencimento)
if agora < inicio_validade:
    situacao = "Ainda Não Válido"
elif agora <= vencimento:
    situacao = "Válido"
else:
    situacao = "Expirado"
print("Situação:", situacao)
#print(certificado)

#print("Certificado Recebido com Sucesso!")
conexao_segura.close()

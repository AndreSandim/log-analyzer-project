import re
from collections import Counter

# Caminho do arquivo de log simulado
LOG_FILE = "auth.log"

print("=" * 50)
print("🔍 INICIANDO ANÁLISE DE LOGS DE SEGURANÇA...")
print("=" * 50)

total_falhas = 0
ips_falhos = []

# OBJETIVO 1: Ler o arquivo e contar o total de falhas
with open(LOG_FILE, "r") as file:
    for linha in file:
        if "WARNING: Failed password" in linha:
            total_falhas += 1
            
            # Expressão regular para capturar o IP da linha atual
            ip_encontrado = re.search(r"from IP (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", linha)
            if ip_encontrado:
                ips_falhos.append(ip_encontrado.group(1))

print(f"📊 Total de tentativas de login falhas detectadas: {total_falhas}\n")

# OBJETIVO 2: Lógica avançada para alertar IPs com mais de 3 falhas
print("🚨 VERIFICANDO SUSPEITAS DE ATAQUE DE FORÇA BRUTA (MÁX 3 TENTATIVAS):")
print("-" * 50)

contador_ips = Counter(ips_falhos)
ataques_detectados = 0

for ip, contagem in contador_ips.items():
    if contagem > 3:
        print(f"🔥 ALERTA VERMELHO: O IP [{ip}] falhou {contagem} vezes consecutivas! Possível ataque direcionado.")
        ataques_detectados += 1
    else:
        print(f"⚠️ Atividade suspeita menor: IP [{ip}] falhou {contagem} vez(es).")

if ataques_detectados == 0:
    print("\n✅ Nenhum ataque de força bruta crítico bloqueado acima do limite.")
print("=" * 50)

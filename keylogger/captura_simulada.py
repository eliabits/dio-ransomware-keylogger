
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_LOG = BASE_DIR / "keylogger" / "registro.txt"

print("=" * 40)
print("       KEYLOGGER SIMULADO")
print("=" * 40)

print("\nSimulacao educacional de registro de texto.")
print("Digite uma mensagem voluntariamente.")
print("Digite SAIR para encerrar.\n")

while True:
    entrada = input("Digite: ")

    if entrada.strip().upper() == "SAIR":
        print("\nSimulacao encerrada.")
        break

    horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{horario}] {entrada}\n")

    print("[+] Entrada registrada localmente.")

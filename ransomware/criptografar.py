
from pathlib import Path
from cryptography.fernet import Fernet

# Diretórios fixos da simulação
BASE_DIR = Path(__file__).resolve().parent.parent
TEST_DIR = BASE_DIR / "testes" / "arquivos_teste"
KEY_FILE = BASE_DIR / "testes" / "chave.key"

# Cria uma chave local caso ainda não exista
if not KEY_FILE.exists():
    chave = Fernet.generate_key()
    KEY_FILE.write_bytes(chave)
    print("[+] Chave criptográfica criada.")

# Carrega a chave
fernet = Fernet(KEY_FILE.read_bytes())

print("\n=== RANSOMWARE SIMULADO ===")

# Processa somente arquivos .txt diretamente na pasta de testes
for arquivo in TEST_DIR.iterdir():
    if arquivo.is_file() and arquivo.suffix == ".txt":
        conteudo = arquivo.read_bytes()

        criptografado = fernet.encrypt(conteudo)

        destino = arquivo.with_name(arquivo.name + ".enc")
        destino.write_bytes(criptografado)

        print(f"[+] Arquivo simulado: {arquivo.name}")

print("\n[!] Simulação concluída.")
print("[!] Os arquivos originais foram preservados.")

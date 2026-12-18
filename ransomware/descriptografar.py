
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

BASE_DIR = Path(__file__).resolve().parent.parent
TEST_DIR = BASE_DIR / "testes" / "arquivos_teste"
KEY_FILE = BASE_DIR / "testes" / "chave.key"

if not KEY_FILE.exists():
    raise SystemExit("[ERRO] Chave criptográfica não encontrada.")

fernet = Fernet(KEY_FILE.read_bytes())

print("\n=== RECUPERAÇÃO DE ARQUIVOS ===")

for arquivo in TEST_DIR.glob("*.txt.enc"):
    try:
        conteudo = arquivo.read_bytes()
        recuperado = fernet.decrypt(conteudo)

        destino = arquivo.with_name(
            arquivo.name.removesuffix(".enc") + ".restaurado.txt"
        )

        destino.write_bytes(recuperado)

        print(f"[+] Recuperado: {destino.name}")

    except InvalidToken:
        print(f"[ERRO] Chave inválida: {arquivo.name}")

print("\n[!] Processo de recuperação concluído.")

"""Para front e back: roda os testes ao fim do turno e só fala se falharem."""
import json
import os
import subprocess
import sys

if json.load(sys.stdin).get("stop_hook_active"):
    sys.exit(0)  # já avisou uma vez neste turno: evita laço

raiz = os.environ.get("CLAUDE_PROJECT_DIR", ".")
os.chdir(raiz)
mudou = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
if not any(linha.endswith((".java", ".ts", ".tsx", ".sql", ".xml")) for linha in mudou.splitlines()):
    sys.exit(0)

if os.path.exists("mvnw"):
    comando = ["./mvnw", "-q", "test"]
elif os.path.exists("gradlew"):
    comando = ["./gradlew", "-q", "test"]
elif os.path.exists("package.json"):
    comando = ["npm", "test", "--silent"]
else:
    sys.exit(0)

resultado = subprocess.run(comando, capture_output=True, text=True)
if resultado.returncode:
    fim = (resultado.stdout + resultado.stderr).strip().splitlines()[-30:]
    print("Testes falharam:\n" + "\n".join(fim), file=sys.stderr)
    sys.exit(2)

#!/usr/bin/env bash
# Maquina externa (Linux, macOS ou WSL). Pode rodar quantas vezes quiser; mostra o que falta.
set -euo pipefail
cd "$(dirname "$0")"
PATH="$HOME/.local/bin:$PATH"
for c in python3 ssh ssh-keygen git; do command -v $c >/dev/null || { echo "falta instalar: $c"; exit 1; }; done
python3 -c 'import sys; sys.exit(sys.version_info < (3, 8))' || { echo "precisa de Python 3.8+"; exit 1; }
mkdir -p keys runs; chmod 700 keys; chmod +x bin/am5 bin/aux-mcp tools/*.py
[ -f keys/am5_ed25519 ] || ssh-keygen -q -t ed25519 -N '' -C am5-tuner -f keys/am5_ed25519
PUB=$(cat keys/am5_ed25519.pub); HOST=$(sed -n 's/^HOST=//p' env.conf); falta=0
echo "Chave publica do testador: $PUB"; echo
if ./bin/am5 doctor 2>/dev/null; then :; else falta=1
  echo "[FALTA] PVE: autorize a chave (pede a senha do root):"; echo "  ssh $HOST \"am5-authorize '$PUB'\""; fi
if [ -d .git ]; then
  # se o git ja acessa o GitHub (ex.: deploy key propria em ~/.ssh), mantem; senao usa a chave do testador
  if ! GIT_SSH_COMMAND="$(git config core.sshCommand || echo ssh) -o BatchMode=yes -o ConnectTimeout=8" git ls-remote -q origin >/dev/null 2>&1; then
    # chave oficial do GitHub (docs.github.com), para nao aceitar host desconhecido
    echo 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' > keys/known_hosts_github
    git config core.sshCommand "ssh -i '$PWD/keys/am5_ed25519' -o IdentitiesOnly=yes -o UserKnownHostsFile='$PWD/keys/known_hosts_github'"
  fi
  git config user.name >/dev/null || git config user.name am5-tuner
  git config user.email >/dev/null || git config user.email am5-tuner@localhost
  if git ls-remote -q origin >/dev/null 2>&1; then echo "GitHub ok"; else falta=1
    echo "[FALTA] GitHub: adicione a chave acima em Settings > Deploy keys do repositorio, com 'Allow write access'"; fi
fi
if ! command -v claude >/dev/null; then falta=1; echo "[FALTA] Claude Code nao encontrado no PATH"
elif claude mcp list 2>/dev/null | grep -q '^one-kvm:.*Connected'; then echo "MCP one-kvm ok"; else falta=1
  echo "[FALTA] MCP do One-KVM (v261101 ou mais nova; ative o MCP nas configuracoes dele e copie a API key):"
  echo "  claude mcp add --transport http one-kvm http://IP-DO-KVM:PORTA/mcp --header \"Authorization: Bearer API_KEY\""; fi
python3 -c 'import cv2, numpy' 2>/dev/null && command -v tesseract >/dev/null && echo "OCR ok" || { falta=1
  echo "[FALTA] OCR do tools/bios.py: apt install tesseract-ocr python3-opencv python3-numpy"; }
# auxiliares por MCP (bin/aux-mcp): sempre re-registra, para pegar caminho e versao atuais
if command -v claude >/dev/null; then
  for b in codex agy; do claude mcp remove "$b" >/dev/null 2>&1 || true; claude mcp add "$b" -- "$PWD/bin/aux-mcp" "$b" >/dev/null; done
fi
if ! command -v codex >/dev/null; then falta=1; echo "[FALTA] Codex CLI (auxiliar; a campanha roda sem ele): https://github.com/openai/codex/releases"
elif codex login status >/dev/null 2>&1; then echo "Codex ok"; else falta=1; echo "[FALTA] login do Codex (auxiliar): codex login --device-auth"; fi
if ! id aux >/dev/null 2>&1 || [ ! -x /home/aux/.local/bin/agy ]; then falta=1
  echo "[FALTA] agy (auxiliar; a campanha roda sem ele): useradd -m aux e, como aux, curl -fsSL https://antigravity.google/cli/install.sh | bash"
elif runuser -u aux -- env -i HOME=/home/aux PATH=/home/aux/.local/bin:/usr/bin:/bin GEMINI_FORCE_FILE_STORAGE=true agy login --status >/dev/null 2>&1
  then echo "agy ok"; else falta=1; echo "[FALTA] login do agy (auxiliar): runuser -u aux -- env HOME=/home/aux GEMINI_FORCE_FILE_STORAGE=true /home/aux/.local/bin/agy login --no-browser"; fi
echo; [ $falta = 0 ] && echo "Tudo pronto: rode 'claude' nesta pasta." || echo "Resolva os itens [FALTA] e rode ./install.sh de novo."

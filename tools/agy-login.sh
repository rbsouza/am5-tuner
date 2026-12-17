#!/bin/bash
# Login do agy (auxiliar Gemini, usuario aux) sem o assistente-vm.
#   tools/agy-login.sh            mostra o link (abre a sessao de login se precisar)
#   tools/agy-login.sh CODIGO     entrega o codigo que a pagina do Antigravity mostrou e confere o login
set -euo pipefail
S=agy-login
ENV="env -i HOME=/home/aux USER=aux TERM=xterm-256color TZ=UTC LANG=C.UTF-8 PATH=/home/aux/.local/bin:/usr/bin:/bin GEMINI_FORCE_FILE_STORAGE=true AGY_CLI_DISABLE_AUTO_UPDATE=true"
logado() { runuser -u aux -- $ENV agy login --status >/dev/null 2>&1; }
logado && { echo "agy ja esta logado"; exit 0; }
if [ $# -eq 0 ]; then
  if ! tmux has-session -t $S 2>/dev/null; then
    tmux new -d -s $S -x 250 -y 50 "runuser -u aux -- $ENV agy login --no-browser; sleep 3600"
  fi
  for _ in $(seq 25); do tmux capture-pane -pt $S -J | grep -q 'https://' && break; sleep 1; done
  tmux capture-pane -pt $S -J | grep -oE 'https://[^ ]+' | head -1
  echo "Abra o link, entre na conta Google e rode: tools/agy-login.sh <codigo que a pagina mostrar>"
  exit 0
fi
tmux has-session -t $S 2>/dev/null || { echo "nao ha sessao de login aberta: rode tools/agy-login.sh sem argumento"; exit 1; }
tmux send-keys -t $S -l "$1"; tmux send-keys -t $S Enter
for _ in $(seq 30); do logado && { echo "agy logado"; tmux kill-session -t $S; exit 0; }; sleep 1; done
echo "login nao confirmou; tela da sessao:"; tmux capture-pane -pt $S -J | tail -6; exit 1

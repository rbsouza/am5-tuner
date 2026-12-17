#!/usr/bin/env python3
"""Preenche um campo numerico da Click BIOS X: clica (com o atraso do mouse tratado), digita o valor e Enter.

Uso: tools/campo.py <x> <y> <valor>      (x, y em fracao da tela, como no tools/kvm.py clicar)
Confira o resultado numa captura; a BIOS nao devolve erro se o clique cair em outro lugar.
"""
import importlib.util
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('bios', os.path.join(AQUI, 'bios.py'))
bios = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bios)

x, y, valor = sys.argv[1:4]
subprocess.run([sys.executable, os.path.join(AQUI, 'kvm.py'), 'clicar', x, y], capture_output=True)
time.sleep(3)
bios.kvm('one_kvm_execute_actions', {'actions': [{'type': 'type', 'text': valor}, {'type': 'wait', 'ms': 1500},
         {'type': 'keypress', 'keys': ['enter'], 'hold_ms': 80}]}, False, timeout=60)
time.sleep(4)

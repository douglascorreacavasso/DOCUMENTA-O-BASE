# -*- coding: utf-8 -*-
"""Exemplo mínimo do modo python: lê um dado empacotado ao lado do .exe e sai com 0."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(AQUI, "dados", "config.json"), encoding="utf-8") as f:
    sys.exit(0 if json.load(f).get("ok") else 1)

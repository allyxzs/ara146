import argparse
import json
import sys
from pathlib import Path

from . import core
from .server import servir

AJUDA = """ARA 146 Direitos Básicos — cidadania, contratos e consumo consciente.

Uso: ara146 <comando> [opções]

Comandos:
  demo                          demonstração offline (caso fictício fixo)
  cenarios                      lista os cenários educacionais (JSON)
  analisar ARQUIVO.json         prazos, documentos e cláusulas de um caso
  grafico [ARQUIVO]             gera assets/grafico.svg (ou o caminho dado)
  serve [--porta N]             interface web em 127.0.0.1:1460
  --version / --help

Conteúdo educacional, não é aconselhamento jurídico. Nada sai da máquina.
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("help", "-h", "--help"):
        print(AJUDA)
        return 0
    if argv[0] in ("--version", "version"):
        print(f"ara146 {core.VERSAO}")
        return 0
    comando, resto = argv[0], argv[1:]
    p = argparse.ArgumentParser(prog=f"ara146 {comando}")
    try:
        if comando == "demo":
            print(json.dumps(core.demo(), ensure_ascii=False, indent=2))
        elif comando == "cenarios":
            print(json.dumps(core.listar_cenarios(),
                             ensure_ascii=False, indent=2))
        elif comando == "analisar":
            p.add_argument("arquivo")
            a = p.parse_args(resto)
            entrada = json.loads(Path(a.arquivo).read_text(encoding="utf-8"))
            print(json.dumps(core.analisar(entrada),
                             ensure_ascii=False, indent=2))
        elif comando == "grafico":
            p.add_argument("arquivo", nargs="?", default="assets/grafico.svg")
            a = p.parse_args(resto)
            destino = Path(a.arquivo)
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(core.grafico_svg(), encoding="utf-8")
            print(f"gráfico em {destino}")
        elif comando == "serve":
            p.add_argument("--porta", type=int, default=core.PORTA)
            a = p.parse_args(resto)
            servir(a.porta)
        else:
            print(f"comando desconhecido: {comando}\n\n{AJUDA}",
                  file=sys.stderr)
            return 2
    except (core.ErroDireitos, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0

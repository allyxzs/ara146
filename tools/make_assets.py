#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (820x460) com PIL.

Cena: dashboard azul-marinho com vidro, balança neon azul (pratos que
sobem/descem no GIF) e cartões de direitos com os valores reais da demo.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from direitos_basicos import core  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
L, A = 820, 460
FUNDO = (5, 13, 31)
VIDRO = (18, 34, 66)
NEON = (56, 189, 248)
TEXTO = (234, 242, 255)
SUAVE = (143, 179, 232)


def fonte(tamanho, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    for pasta in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        caminho = pasta + nome
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def cena(fase):
    d = core.demo()
    img = Image.new("RGB", (L, A), FUNDO)
    dr = ImageDraw.Draw(img, "RGBA")
    dr.ellipse([520, -220, 980, 180], fill=(18, 58, 122, 160))
    dr.ellipse([-220, 300, 220, 620], fill=(10, 42, 94, 150))
    dr.text((34, 26), "ARA 146 · Direitos Básicos", font=fonte(30, True),
            fill=TEXTO)
    dr.text((34, 66), "cidadania, contratos e consumo consciente",
            font=fonte(16), fill=SUAVE)
    # cartão-herói da balança
    dr.rounded_rectangle([34, 104, 470, 404], 22, fill=VIDRO + (215,),
                         outline=NEON + (120,), width=2)
    inclinacao = math.sin(fase * math.pi * 2) * 14
    cx, cy = 252, 176
    dr.rectangle([cx - 6, cy, cx + 6, 322], fill=NEON)
    dr.polygon([(cx - 52, 348), (cx + 52, 348), (cx + 26, 322),
                (cx - 26, 322)], fill=(14, 165, 233))
    for lado in (-1, 1):
        px = cx + lado * 150
        py = cy - lado * inclinacao
        dr.line([(cx, cy), (px, py)], fill=(125, 211, 252), width=7)
        dr.line([(px, py), (px - 34, py + 52)], fill=SUAVE, width=3)
        dr.line([(px, py), (px + 34, py + 52)], fill=SUAVE, width=3)
        dr.pieslice([px - 46, py + 26, px + 46, py + 82], 0, 180, fill=NEON)
    dr.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=TEXTO)
    dr.text((150, 362), f"{d['dias_desde_evento']} dias desde a compra · "
            f"resta {d['direitos'][0]['dias_restantes']} dia",
            font=fonte(16, True), fill=(125, 211, 252))
    # cartões de direitos à direita
    cartoes = [
        ("Arrependimento (online)", "7 dias", NEON),
        ("Garantia legal durável", "90 dias", (52, 211, 153)),
        ("Conserto ou troca", "30 dias", (167, 139, 250)),
        ("Documentos em mãos", f"{d['prontidao_documentos_pct']}%",
         (251, 191, 36)),
    ]
    y = 104
    for titulo, valor, cor in cartoes:
        dr.rounded_rectangle([492, y, 786, y + 66], 18, fill=VIDRO + (215,),
                             outline=cor + (130,), width=2)
        dr.text((512, y + 10), titulo, font=fonte(15), fill=SUAVE)
        dr.text((512, y + 30), valor, font=fonte(24, True), fill=cor)
        y += 78
    dr.text((34, 424), "educacional, não é aconselhamento jurídico · "
            "127.0.0.1:1460", font=fonte(14), fill=(251, 191, 36))
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(0.12).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(i / 12) for i in range(12)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("print.png e demo.gif gerados (820x460, 12 quadros)")


if __name__ == "__main__":
    main()

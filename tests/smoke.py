#!/usr/bin/env python3
"""Teste de fumaça do Space Debris Hunters.

Abre index.html num Chromium sem interface e confere o essencial:
  - nenhum erro de script;
  - só um cartão (menu, pausa ou fim de jogo) visível por vez;
  - iniciar, jogar, pausar, continuar e redimensionar funcionam.

Uso:   python3 tests/smoke.py            (cerca de 20 s)
       python3 tests/smoke.py --full     (espera o fim de jogo, até 3 min)
Requer: pip install playwright && playwright install chromium
"""
import math, pathlib, sys
from playwright.sync_api import sync_playwright

URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()
FULL = "--full" in sys.argv
falhas = []

def confere(ok, msg):
    print(("  ok    " if ok else "  FALHA ") + msg)
    if not ok: falhas.append(msg)

def cartoes(pg):
    return [i for i in ("ovMenu", "ovPause", "ovOver") if pg.is_visible("#" + i)]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1100, "height": 700})
    erros = []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    # fontes do Google podem estar bloqueadas em CI: não contam como erro do jogo
    pg.on("console", lambda m: m.type == "error" and "fonts.g" not in m.text and "ERR_" not in m.text and erros.append(m.text))
    pg.goto(URL); pg.wait_for_timeout(1200)

    confere(cartoes(pg) == ["ovMenu"], "menu: só o cartão do menu aparece")
    confere(pg.get_attribute("#app", "data-mode") == "menu", "menu: data-mode = menu")
    confere(pg.evaluate("getComputedStyle(document.getElementById('bg').parentElement).display") == "block", "menu: fundo espacial visível")

    pg.click("#bStart"); pg.wait_for_timeout(600)
    confere(cartoes(pg) == [], "partida: nenhum cartão aparece")
    confere(pg.get_attribute("#app", "data-mode") == "play", "partida: data-mode = play")
    pg.mouse.move(550, 120); pg.mouse.down()
    for i in range(40):
        pg.mouse.move(550 + 380 * math.cos(i / 5), 350 + 240 * math.sin(i / 5)); pg.wait_for_timeout(150)
    pg.mouse.up()
    pg.keyboard.down("Space"); pg.wait_for_timeout(500); pg.keyboard.up("Space")
    pg.keyboard.press("KeyE"); pg.wait_for_timeout(300)

    if pg.get_attribute("#app", "data-mode") == "play":
        pg.keyboard.press("KeyP"); pg.wait_for_timeout(300)
        confere(cartoes(pg) == ["ovPause"], "pausa: só o cartão de pausa aparece")
        pg.click("#bResume"); pg.wait_for_timeout(300)
        confere(pg.get_attribute("#app", "data-mode") == "play", "pausa: continuar volta a jogar")
    else:
        print("  (a partida terminou cedo; pulando o teste de pausa)")

    pg.set_viewport_size({"width": 390, "height": 760}); pg.wait_for_timeout(500)
    pg.set_viewport_size({"width": 1100, "height": 700}); pg.wait_for_timeout(500)
    confere(pg.evaluate("document.getElementById('c').width > 0"), "redimensionar: canvas continua válido")

    if FULL:
        for _ in range(180):
            if pg.get_attribute("#app", "data-mode") == "over": break
            pg.wait_for_timeout(1000)
        confere(pg.get_attribute("#app", "data-mode") == "over", "fim de jogo alcançado")
        confere(cartoes(pg) == ["ovOver"], "fim de jogo: só o cartão de fim aparece")
        pg.click("#bAgain"); pg.wait_for_timeout(500)
        confere(pg.get_attribute("#app", "data-mode") == "play", "jogar de novo funciona")

    confere(not erros, "sem erros de script" + ("" if not erros else ": " + "; ".join(erros[:3])))
    b.close()

print("\n" + ("TUDO CERTO" if not falhas else f"{len(falhas)} FALHA(S)"))
sys.exit(1 if falhas else 0)

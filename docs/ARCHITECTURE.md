# Arquitetura do protótipo

Todo o jogo está em `index.html`: marcação e CSS no topo, JavaScript num único bloco `<script>` dentro de uma função anônima. Este documento é o mapa para quem vai mexer no código.

## Seções do JavaScript

Cada seção é marcada por um comentário `/* ---------- nome ---------- */`.

| Seção | O que faz |
|---|---|
| tamanho | `resize()` calcula `W`, `H`, a escala `S` e os raios (`SHIP`, `GR`, `FR`, `TR`, `BHR`, `SHR`). |
| áudio | Sons sintetizados com Web Audio (`tone`, `noise`, `sfx`) e a voz da base (`speak`). |
| estado | Objeto `G` com o estado da partida, `newGame()`, entrada do jogador (`inp`, `keys`) e estrelas de fundo. |
| criação de objetos | `spawnAst`, `spawnFrags`, `spawnDeb`, `spawnPirate`, `spawnBH` (escolhe o ponto mais cheio da tela com `bhSpot`). |
| efeitos e pontuação | Partículas (`boom`), `addScore`, `killObj`, `giveUpgrade`, `collect`, `hurt`, `activateField`. |
| mensagens da base | `say()` mostra o aviso e fala o texto. |
| física | `update(dt)`: mira, temporizadores, raio trator, disparo, surgimento, movimento, buraco negro, colisões. |
| desenho | `draw()`: tudo é desenhado em `canvas` 2D, sem imagens externas. |
| HUD | `hud()` atualiza os elementos HTML (pontos, casco, upgrades ativos, botões de habilidade). |
| fluxo do jogo | Menu, pausa e fim de jogo (`startGame`, `gameOver`, `togglePause`). |
| entrada | Eventos de ponteiro (mouse e toque) e teclado. |
| laço principal | `requestAnimationFrame`, com `dt` limitado a 50 ms. Se a partida ficar lenta, `degrade()` reduz o DPR do canvas e depois desliga os brilhos (`FX`). |

## Modos e estado

- `mode` pode ser `menu`, `play`, `paused` ou `over`.
- No menu e no fim de jogo não há simulação: só o fundo espacial animado (`drawBackdrop`), com sol e dois planetas. `update()` e `draw()` rodam em `play`; em `paused` a cena é desenhada uma única vez (e de novo se a janela for redimensionada).
- Objetos ficam em listas: `G.ast` (asteroides), `G.frag` (fragmentos), `G.deb` (escombros), `G.pir` (piratas), `G.bul` (tiros), `G.par` (partículas) e `G.pop` (textos flutuantes). Cada objeto tem um campo `k` com o tipo e `dead` para remoção no fim do quadro.
- `G.bh` guarda o buraco negro atual, com os estados `warn`, `on` e `end`.

## Constantes para balanceamento

Valores atuais do protótipo. `S` é a escala da tela (entre 0,75 e 1,5).

### Nave e habilidades

| Item | Valor | Onde |
|---|---|---|
| Cascos | 3 | `newGame` |
| Invulnerabilidade após dano | 1,6 s | `hurt` |
| Escombros necessários para reparar 1 casco | 5 | `collect` |
| Campo gravitacional (raio) | 206,25 × `S` | `resize` (`GR`) |
| Força da gravidade: asteroides / fragmentos / escombros | 95 / 85 / 170 | `update` (chamadas de `grav`) |
| Campo de força: raio, duração, recarga | 150 × `S`, 3 s, 30 s | `resize` (`FR`), `activateField` |
| Raio trator: alcance | 210 × `S` | `resize` (`TR`) |
| Raio trator: gasto / recarga de energia | 28 /s e 14 /s | `update` |
| Raio trator: energia mínima para reativar após esgotar | 30 | `update` |
| Cadência de tiro: normal / metralhadora | 0,33 s / 0,11 s | `update` |
| Velocidade do tiro | 720 × `S` | `shoot` |

### Upgrades

| Upgrade | Duração |
|---|---|
| Escudo | 5 s (pausa durante buraco negro) |
| Metralhadora | até a nave ser atingida |
| Canhão perfurante | 12 s |
| Escopeta espacial | 12 s |
| Satélite defensivo | 10 s (pausa durante buraco negro) |

### Inimigos e eventos

| Item | Valor | Onde |
|---|---|---|
| Asteroide: velocidade | 45 a 95 × `S`, crescendo com o tempo (até +200%) | `spawnAst` |
| Asteroide: raio | 20 a 32 × `S` | `spawnAst` |
| Fragmentos por asteroide | 3 a 5 | `spawnFrags` |
| Intervalo entre asteroides | `max(0,6; 2/(1 + t/80))` s, com variação | `update` |
| Máximo de asteroides na tela | 6 + até 10 (cresce com o tempo) | `update` |
| Escombros: intervalo / máximo | 7 a 12 s / 3 | `update` |
| Pirata: vida, pontos | 3, 10 | `spawnPirate`, `killObj` |
| Pirata: primeiro aviso / primeiro surgimento | 21 s / 24 s | `newGame` (`nextPir`) |
| Pirata: intervalo seguinte | 40 a 65 s | `update` |
| Buraco negro: primeiro aviso | 40 s | `newGame` (`nextBh`) |
| Buraco negro: aviso, duração ativa, intervalo seguinte | 3 s, 2,5 s, 45 a 70 s | `spawnBH`, `update` |
| Buraco negro: alcance de sucção | 290 × `S` | `resize` (`BHR`) |
| Habilidades desligadas por buraco negro | 10 s | `update` |

## Decisões de design do protótipo

Estas escolhas não estavam no design original e podem ser revistas:

- Escombros são imunes ao campo de força, ao escudo e ao satélite.
- A gravidade da nave atrai os asteroides para perto dela (e não os desvia para longe).
- No buraco negro ficam desligados: raio trator, campo de força, escudo e satélite. As armas continuam.
- O 5º escombro com o casco cheio zera o contador sem dar bônus.
- A voz da base usa a síntese de voz do navegador (pt-BR), então o som varia conforme o aparelho.

## Limitações conhecidas

- Não há ranking online. O recorde é salvo só no navegador (`localStorage`).
- Sem testes automatizados.
- Com vários dedos na tela, soltar um deles pode interromper o disparo.
- Código em um único arquivo e uma única função grande (ver [ROADMAP](ROADMAP.md)).

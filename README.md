# Space Debris Hunters

Arcade shooter espacial em HTML5. Você é uma nave fixa no centro da tela: gire 360°, destrua asteroides e piratas, recolha escombros com o raio trator para ganhar upgrades e sobreviva aos buracos negros.

*English: a browser-based space arcade shooter. Rotate your ship, blast asteroids and pirates, tractor-beam wreckage for upgrades, and survive black holes.*

> **Status: protótipo v0.1.** Já é jogável, mas os números ainda precisam de balanceamento e várias funções do design original estão pendentes. Contribuições são muito bem-vindas.

## Jogue

O jogo é um único arquivo, sem dependências e sem etapa de build.

- **Local:** abra o `index.html` no navegador. Se preferir um servidor local: `python3 -m http.server 8000` e acesse `http://localhost:8000`.
- **Online:** https://d1tempo.github.io/Space-Debris-Hunters/ (GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root).

## Como jogar

| Ação | Mouse e teclado | Toque |
|---|---|---|
| Mirar | Mouse, setas ou A/D | Arrastar o dedo |
| Atirar | Segurar o clique, F, W ou seta para cima | Manter o dedo na tela |
| Raio trator | Botão direito ou Espaço | Segurar o botão na tela |
| Campo de força | E ou Q | Tocar o botão na tela |
| Pausar | P ou Esc | Botão "Pausar" |
| Efeito CRT (scanlines) | Botão "Efeito CRT" no menu | Botão "Efeito CRT" no menu |

## Mecânicas do protótipo

- **Pontuação:** asteroide 3 pontos, fragmento 1, escombro coletado 1, pirata 10.
- **Asteroides** se quebram em 3 a 5 fragmentos quando atingidos por tiros.
- **Campo gravitacional permanente** ao redor da nave atrai asteroides, fragmentos e escombros.
- **Escombros** dão um upgrade aleatório: escudo, metralhadora, canhão perfurante, escopeta espacial ou satélite defensivo.
- **Casco:** 3 cascos. A cada 5 escombros coletados, a nave recupera 1 casco.
- **Piratas** roubam escombros e podem ser abatidos (soltam o que carregavam).
- **Buracos negros** aparecem nos pontos mais cheios da tela, limpam os objetos e desligam as habilidades da nave por 10 segundos.
- A **base** avisa por mensagem e por voz (síntese de voz do navegador) sobre eventos importantes.

## Estrutura do repositório

```
index.html                  # o jogo inteiro (HTML + CSS + JS)
docs/GDD.md                 # design original e status de cada item no protótipo
docs/ARCHITECTURE.md        # mapa do código e tabela de constantes para balanceamento
docs/ROADMAP.md             # próximos passos e ideias para contribuir
CONTRIBUTING.md             # como contribuir
.github/                    # modelos de issue e de pull request
```

## Como contribuir

Leia o [CONTRIBUTING.md](CONTRIBUTING.md). Um bom começo é abrir o [ROADMAP](docs/ROADMAP.md), escolher um item e comentar numa issue antes de começar.

## Créditos

- **Ideia e game design:** Frederick Montero ([@d1Tempo](https://github.com/d1Tempo))
- **Programação:** Claude (Anthropic)

## Licença

Ainda não definida pelo autor. Até que um arquivo `LICENSE` seja adicionado, todos os direitos permanecem com o autor do projeto.

## Licenças de terceiros

As fontes Orbitron, Chakra Petch e IBM Plex Mono ficam na pasta `fonts/` e são distribuídas sob a SIL Open Font License 1.1. Os textos das licenças estão em `fonts/LICENSE-*.txt`.

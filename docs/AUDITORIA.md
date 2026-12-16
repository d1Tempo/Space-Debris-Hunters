# Auditoria do código (16/12/2026)

Escopo: `index.html` (1137 linhas, 60 KB, 18 KB comprimido) na versão `cd8891e`. Leitura completa do código, perfil de CPU no Chromium e microbenchmarks. **Nada foi alterado no jogo**: este documento só lista o que encontrei e o que recomendo.

## Como medi, e o limite das medições

Os testes rodaram no Chromium sem GPU (rasterização por software), 1100×700, com DPR 1 e DPR 2. Os números servem para comparar uma coisa com outra, **não** para prever os fps em um celular real. Qualquer item marcado "medido" deve ser reconferido em um aparelho de verdade antes de virar tarefa grande.

| Resultado medido | Valor |
|---|---|
| Tempo de JavaScript por quadro na partida (`update` + `hud`) | menos de 0,05 ms |
| Tempo de `draw()` por quadro na partida típica (10 tiros, 8 asteroides, 4 escombros) | cerca de 0,25 ms (software, indicativo) |
| Coleta de lixo (GC) em 17 s de partida | 43 ms (0,25 %) |
| Memória JS | 10 MB no menu e na partida (leitura grosseira do navegador; não detecta vazamento pequeno) |
| CPU no menu, DPR 1 | cerca de 35–40 % de um núcleo |
| CPU no menu, DPR 2 | saturada (~99 %) |
| CPU na partida, DPR 2 | cerca de 80 % |
| Efeito CRT e `backdrop-filter` do cartão | sem diferença mensurável |
| Gradiente do sol redesenhado por quadro | 4,4 ms em 1×, 19,5 ms em 2×, 1 ms em 0,5× |

**Conclusão principal:** a lógica do jogo é barata. O que pesa é **preenchimento de pixels** (área × DPR²), principalmente no fundo animado do menu. Otimizar a simulação (colisões, arrays) daria ganho desprezível hoje.

## Prioridade alta

### 1. O fundo do menu e do fim de jogo redesenha tudo a cada quadro (`drawBackdrop`)
O sol (gradiente radial de cerca de 1000 px mais o disco) é estático, mas é recalculado e pintado 60 vezes por segundo. Os planetas andam cerca de 10 px/s. Em tela retina (DPR 2) o custo estoura o orçamento de 16,7 ms.

Recomendações, da mais segura para a mais agressiva:
- Desenhar o fundo com DPR 1 (ou 0,5×) e deixar o CSS ampliar. É tudo gradiente suave. Medido: custo cai de ~19,5 ms para ~4,4 ms (1×) ou ~1 ms (0,5×).
- Manter as estrelas numa camada separada, desenhada uma vez em resolução cheia, e animar só sol e planetas.
- Limitar o fundo a 20–30 fps. O movimento é lento demais para notar.
- Criar o contexto com `getContext('2d', { alpha: false })`, pois a camada é opaca.
- **Não** pré-renderizar o sol em um sprite grande: testei e, em DPR 2, ficou *pior* (9,3 ms contra 4,7 ms), porque o blit de uma imagem translúcida gigante também custa por pixel.

### 2. Código morto do modo "demo"
Desde que o fundo do menu virou o cenário espacial, `update()` nunca roda no menu. Continuam no código, sem uso: `newGame(true)` com o ramo `demo`, 19 ocorrências de `G.demo`/`demo` (mira automática, limites de surgimento, guardas em `say`, `draw` e `hud`) e as variáveis `bgB`, `bgAst` e `bgStars` (esta última só é reatribuída). Remover deixa o código menor e menos confuso. `docs/ARCHITECTURE.md` (linha 27) ainda descreve o demo, e o comentário do `:root` no CSS ainda cita "sol listrado e grade em perspectiva".

### 3. A pausa continua desenhando 60 quadros por segundo
No modo `paused`, `update` não roda, mas `draw()` e `hud()` rodam todo quadro (estrelas piscando, varredura girando). Desenhar um quadro ao pausar e parar economiza CPU e bateria.

### 4. O ajuste adaptativo de qualidade (`FX`) pode errar
`frame()` desliga os brilhos depois de 70 quadros com mais de 30 ms. Em um aparelho que limita o `requestAnimationFrame` a 30 fps (modo de baixa energia do iPhone, por exemplo), todo quadro leva ~33 ms, então os brilhos são desligados mesmo sem o aparelho estar lento. Além disso, nunca volta a ligar e não tenta o corte mais barato: reduzir o DPR do canvas do jogo para 1 (4× menos pixels). Sugestão: medir o tempo de trabalho (`performance.now()` ao redor de `update`+`draw`) em vez do intervalo entre quadros, e reduzir primeiro o DPR.

### 5. `resize()` refaz tudo e embaralha as estrelas
`ResizeObserver` e `window.resize` chamam `resize()`; os dois disparam na carga, e no celular a barra de endereço dispara várias vezes. Cada chamada recria dois canvases e **sorteia estrelas novas** (as estrelas do menu "pulam"). Sugestão: sair cedo se W, H e DPR não mudaram, aplicar debounce e guardar as estrelas em coordenadas relativas (0 a 1) ou com gerador de números pseudoaleatórios com semente.

## Prioridade média

### 6. Fontes do Google
Três famílias e sete pesos, com folha de estilo bloqueando a renderização e sem `preconnect` para `fonts.gstatic.com`. Além do desempenho, cada visitante envia o IP ao Google (relevante para a LGPD) e o jogo depende de rede para ficar com a aparência pretendida. Recomendado: hospedar os `.woff2` no repositório, com subconjunto latino, e carregar só o que o jogo usa. Isso também é pré-requisito para funcionar offline (PWA) e dentro de app (Capacitor).

### 7. Custo de desenho que cresce com o número de objetos
`neon()` traça o mesmo caminho 3–4 vezes (dois halos, cor, núcleo branco) para cada objeto, e `halo()` cria um gradiente radial novo por chamada (escombros, piratas, nave, pisca do escombro). Hoje custa pouco, mas cresce com a quantidade de tiros e asteroides. Opções: agrupar todos os tiros do mesmo tipo em um único caminho antes de chamar `neon()`, e guardar os halos em sprites pequenos por cor.

### 8. Alocações por quadro
Não aparece como problema no perfil (GC em 0,25 %), mas é barato de corrigir e ajuda em celulares fracos:
- `for (const arr of [G.ast, G.frag, G.pir])` cria um array novo; são 5 ocorrências, uma delas **dentro do laço de cada tiro**.
- 8 chamadas a `.filter()` por quadro recriam as listas. Dá para remover os mortos no lugar (troca com o último elemento).
- `hit: new Set()` é criado em todo tiro, mas só serve ao canhão perfurante. Criar sob demanda.
- `hud()` chama `Object.keys(UP)` e `forEach` com closures todo quadro.
- `hexA()` converte a cor hexadecimal em texto a cada chamada (7 usos no desenho). Calcular as strings uma vez.

### 9. Distâncias com `Math.hypot`
15 usos, vários em laços de colisão. Comparar o quadrado da distância evita a raiz. É uma microotimização: só vale a pena se o número de objetos crescer bastante.

### 10. Lacunas de metadados
Sem favicon (o navegador pede `/favicon.ico` e recebe 404 no GitHub Pages), sem `<meta name="description">`, `theme-color` ou tags Open Graph para compartilhar o link com prévia. Recomendado também: `<noscript>` com um aviso.

## Clareza e documentação para outros desenvolvedores

### 11. Constantes de balanceamento espalhadas
Os valores de jogo estão como números soltos pelo código (gravidade 95/85/170, campo 3 s/30 s, energia 28/14/30, buraco negro 3 s/2,5 s/10 s/0,6 s, tempos de surgimento, pontos 3/1/10). Alguns estão **acoplados sem aviso**: a animação do buraco negro usa `b.life - 3` e `/ .35`, que só funcionam se o aviso durar exatamente 3 s. Recomendação: um objeto `CFG` no topo do arquivo, com unidades nos comentários, e usar `CFG.bhWarn` nas duas pontas. Isso também alimenta a tabela de `docs/ARCHITECTURE.md`.

### 12. Cabeçalho e mapa do arquivo
O arquivo não tem comentário de abertura. Faltam: lista das seções, descrição do formato do estado `G` e de cada entidade (`k`, `dead`, `r`, `shape`), a máquina de estados de `mode` e do buraco negro, e as unidades (pixels multiplicados por `S`, segundos). Um bloco de 30–40 linhas no início resolveria.

### 13. Repetição que pode virar função
- Zerar entradas (`inp.fire = inp.mouseT = inp.btnT = false; keys.clear()`): 4 lugares → `resetInput()`.
- `document.activeElement.blur()` e `speechSynthesis.cancel()` com guarda: 2–3 lugares cada → `blurActive()` e `stopSpeech()`.
- `spawnDeb` e `spawnDebAt` quase iguais; loops de movimento de `ast` e `frag` iguais.
- Percorrer `[G.ast, G.frag, G.deb, G.pir]`: uma função `eachHazard(fn)`.
- `catch (e) {}` vazio em 9 lugares. Os de `localStorage` são legítimos; centralizar em `store.get/set` deixa a intenção explícita.
- Precedência implícita em `o.dead || b.dead && !b.pierce` (linha 623): colocar parênteses.

### 14. Testes e reprodutibilidade
Não há testes nem aleatoriedade controlável. Sugestões, em ordem de custo:
1. Um teste de fumaça com Playwright (abrir, iniciar, jogar 10 s, verificar que não houve erro de script e que menu/pausa/fim aparecem um de cada vez). Ele teria pegado o bug dos cartões empilhados no `index.html` do GitHub.
2. GitHub Actions rodando esse teste e uma checagem de sintaxe a cada pull request.
3. Trocar `Math.random` por um gerador com semente, ativado por `?seed=123`, para reproduzir relatos de bug.
4. `.editorconfig` e ESLint (sem etapa de build).

### 15. Um arquivo só: vantagem e custo
Manter tudo em um arquivo facilita abrir e publicar. O custo aparece à medida que o código cresce: diffs misturam CSS e JS, não há cache separado, e uma política de segurança (CSP) forte exige `'unsafe-inline'`. Recomendação: continuar assim até o ranking online ou o app entrarem; depois separar em `style.css` e módulos ES (`game.js`, `render.js`, `audio.js`) sem ferramenta de build.

## Acessibilidade e robustez

- Bom: `prefers-reduced-motion` já corta tremor, varredura e fundo animado; `localStorage` sempre protegido por `try`; foco visível nos botões; `aria-live` nas mensagens da base; pausa automática ao perder o foco.
- Falta: descrição textual do estado do jogo para leitores de tela (pontos, casco), opção de desligar o flash vermelho de dano, e controles remapeáveis.
- O áudio cria osciladores novos a cada tiro; com a metralhadora são cerca de 9 por segundo. Funciona, mas vale um limite de vozes simultâneas.

## Ordem sugerida

1. Fundo do menu mais leve (itens 1 e 5). Maior ganho medido.
2. Remover o código do demo e atualizar `ARCHITECTURE.md` (item 2).
3. Parar de redesenhar na pausa e ajustar o `FX` (itens 3 e 4).
4. `CFG`, cabeçalho do arquivo e funções repetidas (itens 11–13).
5. Teste de fumaça com Playwright e GitHub Actions (item 14).
6. Fontes locais, favicon e metadados (itens 6 e 10).
7. Alocações e `neon()` em lote (itens 7–9), só se aparecer lentidão em aparelho real.

---

## Status dos ajustes (16/12/2026)

| Item | Situação | Resultado medido ou verificado |
|---|---|---|
| 1. Fundo do menu mais leve | Feito | CPU do menu em tela 2x: ~100 % para ~29 %; em tela 1x: 35 % para 19 % |
| 5. Redimensionamento estável | Feito | Sem reconstrução quando nada mudou; estrelas não "pulam" mais |
| 2. Código do demo | Feito | 19 usos e 3 variáveis removidos; `ARCHITECTURE.md` atualizado |
| 3. Pausa sem redesenhar | Feito | 0 quadros desenhados durante 1,5 s pausado (antes: 60 por segundo) |
| 4. Qualidade adaptativa | Feito | Aparelho de 30 fps estável mantém os brilhos; aparelho lento perde brilho ou DPR |
| 11–13. `CFG`, cabeçalho, funções repetidas | Feito | Simulação de 200 s sem erro; buraco negro, piratas e sistemas offline funcionam |
| 14. Testes e CI | Feito | `tests/smoke.py`, GitHub Actions, `?seed=N`, `.editorconfig`. O workflow ainda não foi executado no GitHub |
| 6 e 10. Fontes locais, favicon, metadados | Feito | Zero requisições externas; 84 KB de fontes; CSP sem rede |
| 7–9. Alocações, `neon()` em lote, `hypot` | **Não aplicado** | Ver abaixo |

### Por que os itens 7 a 9 não foram aplicados

Implementei e medi com o mesmo cenário (10 asteroides, 4 piratas, 4 escombros, 25 tiros, 80 partículas):

| | `draw` | `update` | Alocação por quadro |
|---|---|---|---|
| Antes | 0,33–0,42 ms | 0,10–0,11 ms | 39–43 KB (perfil: 71 KB) |
| Depois (listas persistentes, halos em sprites, tiros e asteroides em lote) | 0,29–0,34 ms | 0,12 ms | 40–47 KB (perfil: 69 KB) |

A diferença está dentro do ruído da medição. A maior parte da alocação restante vem de números decimais guardados nos objetos (`x`, `y`, `vx`...), que só mudaria com uma estrutura de dados diferente (arrays tipados), uma reescrita grande sem benefício comprovado. Por isso a mudança foi descartada para manter o código simples. Vale reabrir o assunto se um teste em celular real mostrar quedas de fps durante a partida.

### Itens ainda abertos
- Acessibilidade (descrição do estado para leitores de tela, desligar o flash de dano, controles remapeáveis).
- Limite de vozes simultâneas no áudio.
- Separar `index.html` em CSS e módulos JS quando o ranking online ou o app entrarem.
- Confirmar o desempenho em um celular real, já que as medições deste documento usaram um navegador sem GPU.


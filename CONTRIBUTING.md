# Como contribuir

Obrigado pelo interesse em ajudar a melhorar o Space Debris Hunters.

## O que você precisa

Um navegador moderno e um editor de texto. Não há build nem dependências: o jogo inteiro está no `index.html`.

Para rodar localmente, abra o arquivo direto no navegador ou use um servidor estático:

```
python3 -m http.server 8000
```

## Fluxo de trabalho

1. Procure uma issue existente ou abra uma nova descrevendo o que você quer fazer. Para mudanças grandes (por exemplo, dividir o código em módulos), converse antes de começar.
2. Faça um fork e crie uma branch com um nome descritivo, como `balanceamento-buraco-negro` ou `ranking-online`.
3. Faça mudanças pequenas e focadas. Um pull request por assunto.
4. Abra o pull request preenchendo o modelo. Explique o que mudou, por que, e como testar.

## Regras do projeto

- **Sem dependências externas** por enquanto. O jogo deve continuar rodando ao abrir o arquivo.
- **Escala:** distâncias e velocidades são multiplicadas por `S` (escala da tela). Ao criar valores novos, multiplique por `S` para o jogo funcionar em celular e em monitor grande.
- **Mouse, teclado e toque:** qualquer função nova precisa funcionar nos três.
- **Textos do jogo em português.** Código e comentários podem ser em português ou inglês, mas mantenha o padrão do arquivo.
- **Balanceamento:** ao mudar um número, informe o valor antes e depois e o motivo. As constantes estão listadas em [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- **Monetização:** os NFTs do design original foram descartados. Outras formas (anúncios, compras no app) ainda não foram decididas; combine antes numa issue.

## Testes

**Automático:** o teste de fumaça abre o jogo num Chromium sem interface, joga alguns segundos e confere que não há erro de script, que só um cartão (menu, pausa ou fim) aparece por vez e que pausar, continuar e redimensionar funcionam. Está configurado para rodar em cada pull request (GitHub Actions).

```bash
pip install playwright && playwright install chromium
python3 tests/smoke.py          # cerca de 20 s
python3 tests/smoke.py --full   # espera o fim de jogo (até 3 min)
```

**Reproduzir um bug:** abra o jogo com `?seed=123` no final do endereço. Os sorteios (asteroides, escombros, upgrades) passam a seguir sempre a mesma ordem.

**Manual, antes de enviar:** o teste automático não substitui jogar. Jogue pelo menos uma partida de 3 minutos e confira:

- [ ] A tela abre sem erros no console do navegador.
- [ ] Mirar e atirar funcionam com mouse e com toque.
- [ ] Raio trator e campo de força ativam, gastam energia ou recarregam como esperado.
- [ ] Asteroides se quebram em fragmentos e dão pontos.
- [ ] Coletar escombros dá upgrade e, a cada 5, recupera casco se houver dano.
- [ ] Pirata aparece, rouba escombro e pode ser abatido.
- [ ] Buraco negro avisa, limpa objetos e desliga as habilidades por 10 segundos.
- [ ] Fim de jogo mostra a pontuação e permite jogar de novo.
- [ ] Pausa (P ou Esc) congela o jogo.
- [ ] O layout continua bom em tela estreita (cerca de 400 px).

## Reportar bugs

Use o modelo de bug em *Issues*. Informe navegador, dispositivo e os passos para reproduzir.

## Convivência

Seja respeitoso e construtivo nas discussões. Críticas são sobre o código e o design, nunca sobre pessoas.

# Roadmap

Lista de ideias e próximos passos. Cada item pode virar uma issue. Os marcados com **(bom começo)** são menores e adequados para quem está chegando agora.

## Jogabilidade e balanceamento

- [ ] **(bom começo)** Jogar várias partidas e propor ajustes de dificuldade (surgimento, velocidades, durações). Os números estão em [ARCHITECTURE.md](ARCHITECTURE.md).
- [ ] Decidir se a gravidade da nave deve atrair ou desviar os asteroides.
- [ ] Decidir se o progresso de reparo do casco deve ficar guardado quando o casco está cheio.
- [ ] Mais upgrades, incluindo raros e lendários.
- [ ] Novos tipos de asteroide e inimigos; eventos especiais.

## Ranking online

- [ ] Ranking geral (top 50 de todos os tempos) e mensal (zera todo mês).
- [ ] Escolher um backend (serviço gerenciado ou função serverless) e definir como validar pontuações para dificultar trapaça.
- [ ] Tela de ranking e identificação do jogador.

## Código e qualidade

- [ ] Dividir o JavaScript em módulos (entrada, física, desenho, HUD, áudio), com discussão prévia em issue.
- [ ] Extrair a lógica pura (surgimento, colisão, pontuação) para poder testar com Node.
- [ ] Testes automatizados e verificação no CI.
- [ ] **(bom começo)** Conferir e corrigir o comportamento com vários dedos na tela.

## Mobile e plataformas

- [ ] **(bom começo)** Revisar posição e tamanho dos botões em celulares pequenos e em modo paisagem.
- [ ] PWA: instalar na tela inicial e jogar offline.
- [ ] Empacotar para Android e iOS (por exemplo, com Capacitor) e para PC/Mac (por exemplo, Electron ou Tauri).

## Arte, áudio e acessibilidade

- [ ] Arte própria para nave, asteroides, piratas e escombros.
- [ ] Música adaptativa e vozes gravadas para a base.
- [ ] **(bom começo)** Modo de alto contraste ou para daltônicos.
- [ ] **(bom começo)** Opção para reduzir o tremor de tela e controles remapeáveis.

## Monetização

Os NFTs previstos no design original foram **descartados** pelo autor e não fazem parte do projeto. Outras formas de monetização (anúncios, compras dentro do app) ainda não foram decididas: converse numa issue antes de propor qualquer coisa nessa área.

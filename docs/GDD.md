# Game Design Document: Space Debris Hunters

Este é o design original do jogo, seguido do status de cada item no protótipo atual.

## Resumo do jogo

**Space Debris Hunters** é um arcade shooter espacial para navegador e multiplataformas, onde o jogador controla uma nave fixa no centro da tela, girando 360° e disparando contra asteroides, fragmentos e naves piratas que atravessam o cenário. Escombros de naves espaciais podem ser coletados com um raio trator, concedendo upgrades temporários e permanentes. A tela é dinamicamente desafiadora, com eventos como buracos negros que limpam fragmentos e desabilitam habilidades da nave temporariamente.

## Mecânicas de jogo

- **Nave no centro da tela**, controlada para girar em 360° e disparar.
- **Campo gravitacional permanente** ao redor da nave, atraindo objetos (asteroides, fragmentos e escombros) que entrem nesse raio.
- **Campo de força (habilidade especial)** destrói imediatamente qualquer objeto (exceto buracos negros) que entrar em seu raio enquanto ativo. Não atrai nem repele.
- **Raio trator**, acionável pelo jogador, para puxar escombros de naves até a nave.
- **Asteroides e fragmentos** surgem nas bordas da tela e se movimentam diagonalmente. Asteroides podem se fragmentar em até 5 pedaços ao serem atingidos.
- **Naves piratas** surgem esporadicamente para roubar escombros. São abatíveis pelos disparos da nave.
- **Buracos negros** surgem nos pontos mais cheios da tela para limpar fragmentos e asteroides, sugando-os por 2-3 segundos. Desativam as habilidades da nave por até 10 segundos.
- **Sistema de pontuação:**
  - Asteroide destruído: 3 pts
  - Fragmento destruído: 1 pt
  - Escombro coletado: 1 pt
- **Ranking online:** geral permanente (top 50 de todos os tempos) e mensal (reset a cada mês).

## Upgrades e habilidades via escombros

Cada escombro de nave coletado oferece um bônus aleatório:

- **Escudo protetor:** destrói objetos ao contato por 5 segundos.
- **Metralhadora:** triplica a cadência de disparos. Permanente até ser atingido.
- **Canhão perfurante:** tiro contínuo que atravessa múltiplos objetos.
- **Escopeta espacial:** 3 tiros simultâneos em formato triangular.
- **Satélite defensivo:** orbita a nave destruindo objetos ao contato, dura 10 segundos.

As habilidades podem funcionar simultaneamente se coletadas dentro de suas durações.

## Eventos e mensagens de base

- Mensagens de voz da base alertam ou parabenizam o jogador.
- Avisos prévios de buracos negros e naves piratas.

## Plataformas previstas

- Navegador (web)
- Android
- iOS
- Steam (PC/Mac)

## Futuro e monetização

- A venda de NFTs, as recompensas em NFTs para o ranking e os royalties de revenda, previstos no design original, foram **descartados** pelo autor.
- Outras formas de monetização (como anúncios ou compras dentro do app) ainda não foram decididas.

---

## Status no protótipo v0.1

| Item do design | Status | Observação |
|---|---|---|
| Nave central com giro de 360° e disparo | Feito | Mouse, teclado e toque |
| Campo gravitacional permanente | Feito | Atrai asteroides, fragmentos e escombros |
| Campo de força | Feito | 3 s de duração e 20 s de recarga (valores definidos no protótipo) |
| Raio trator | Feito | Funciona com barra de energia |
| Asteroides e fragmentos | Feito | 3 a 5 fragmentos por asteroide |
| Naves piratas | Feito | Roubam escombros e fogem |
| Buracos negros | Feito | Aviso de 3 s, sucção de 2,5 s, habilidades desligadas por 10 s |
| Pontuação (3 / 1 / 1) | Feito | Mais 10 pontos por pirata |
| Cinco upgrades de escombros | Feito | Durações do canhão perfurante e da escopeta definidas no protótipo (12 s) |
| Mensagens de voz da base | Parcial | Texto na tela e síntese de voz do navegador, sem áudio gravado |
| Ranking online | Pendente | Há só um recorde local no navegador |
| Android, iOS e Steam | Pendente | Hoje roda no navegador, inclusive no celular |
| NFTs | Descartado | Decisão do autor (dez/2026) |

### Adições do protótipo que não estavam no design original

- 3 cascos, com reparo de 1 casco a cada 5 escombros coletados.
- Pirata vale 10 pontos, tem 3 de vida e solta escombros ao ser destruído.
- Escombros são imunes ao campo de força, ao escudo e ao satélite.
- Durante o buraco negro ficam desligados o raio trator, o campo de força, o escudo e o satélite.
- Botões na tela para raio trator e campo de força, para jogar no celular.

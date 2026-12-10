# 07 · Motion e câmera (o ofício)

Como as animações e a câmera se movem bem, em qualquer estilo. Valores em quadros a 30 fps. **O que o estilo do editor ou do cliente disser vale mais.** Parte deste ofício vem do fluxo público de Lucas Leite (ver `NOTICE.md`), somada ao que foi aprovado em projetos da BNR.

## 0. Princípios
- **O visual nasce da fala.** Para cada ideia, a forma visual que explica melhor aquela ideia. A palavra grande entra **na hora em que é dita**.
- **Um protagonista por vez.** **Alinhamento caprichado:** desalinhamento é o que mais passa amadorismo.
- **Mostrar a coisa de verdade** quando dá (o produto, a tela, o resultado), em vez de um card genérico com o nome.
- **Nada linear, nada travado, nada aparecendo seco.** Toda entrada e saída tem transição **e** efeito sonoro.
- **Identidade por cliente:** nunca reaproveitar cores e fontes de um em outro. De referência, só a técnica.

## 1. Velocidades
| Camada | Velocidade |
|---|---|
| Entrada de elemento | ~15 q (0,5 s); opacidade e foco em 6–10 q |
| Saída de elemento | ~8 q (0,25 s), sempre mais rápida que a entrada |
| Texto | 6–12 q por palavra |
| Câmera | lenta: 1,5–3,5 s |
O contraste de velocidades é o que dá fluidez: entrada rápida sobre câmera lenta.

## 2. Curvas por papel
| Papel | Curva | Duração |
|---|---|---|
| Entrada | ease-out em posição/escala (overshoot é gosto); opacidade e foco mais curtos | ~15 q |
| Saída | ease-in, um movimento só (encolhe/cai + desfoque + fade) | ~8 q |
| Punch para destacar | in-out assimétrico, pico ~30% | ~1–1,7 s |
| Troca de item (carrossel) | in-out forte | 13 q + ~7 parado |
| Escurecer/desfocar fundo | in-out suave | ~14 q |
| Speed ramp (troca de cena) | acelera (ease-in forte) → corte no quadro mais rápido → freia (ease-out forte) | ~1 s + ~1,5 s |
No DaVinci: keyframes com curva (não lineares). Em código: `power4.in`/`expo.out` (GSAP) ou equivalentes.

## 3. Entradas, saídas e texto
- **Cascata:** 2–4 q entre itens irmãos; o próximo começa antes de o anterior assentar.
- **Linhas no ritmo da fala:** palavras entram uma a uma quando são ditas e a linha se recentraliza a cada palavra; ou a linha aparece apagada e cada palavra acende. Nunca revelar palavra por palavra deixando o começo torto.
- **Tempo de leitura:** um letreiro não sai colado na última palavra; segura ~1–1,5 s depois.
- **Texto animado no estilo BNR (Fusion Text+):** três camadas entrando em sequência, de cima para baixo, bem juntas, no terço inferior abaixo do rosto; linhas alinhadas à esquerda no visual (centro com X compensado pela largura; no Fusion, Y = 0 é embaixo). Seguir os modelos do projeto do editor.

## 4. Trocas de cena
Variar sem repetir em sequência: empurrão, íris, chicote, escurecer, speed ramp, corte com assentamento (a cena nova entra ~5% maior e assenta em ~6 q), flash de brilho curto (bom para cobrir emenda difícil).
- **Speed ramp:** a cena sai acelerando numa direção e a nova chega **na mesma direção e velocidade** e freia longa. O conteúdo ainda tem que estar no quadro no corte (em 1080p, ~700 px de percurso na saída, ~560 px na chegada). A chegada nunca para seco.

## 5. Câmera sobre a pessoa (zoom e reenquadre)
**Base (pode ser automática):**
- Alternância de planos a cada corte: aberto (100%) e fechado (ex.: 112–125%). Disfarça o jump cut.
- Aproximação lenta e contínua por baixo (3–8% por segmento).
- Primeiro segmento e assunto novo começam abertos.

**Casada com as animações (o que mais dá dinamismo):**
- Antes de uma animação que entra no corte: a câmera **acelera para dentro** do rosto nos últimos 0,2–0,25 s (+7% a +18%).
- Depois de uma animação que sai rápida: a câmera **chega andando na mesma direção** e freia (0,4–0,6 s). Saída para cima → chega de baixo.
- Sobreposição lateral: o rosto vai para o terço oposto (escala ~133–140%) só enquanto a animação está na tela, e volta ao centro quando ela sai.
- Card embaixo: o rosto sobe um pouco. Sob tela cheia a câmera não aparece: não gaste movimento ali.

**Ênfases:** punch seco na palavra de ápice (entra ~5–7% acima e assenta em ~0,3 s); zoom com speed ramp quando a viagem até o close importa. Varie as formas.

**Cuidados (cada um pareceu bug quando aconteceu):**
- Nada de salto de escala no meio de um take visível; salto só onde fica escondido (corte, saída de tela cheia).
- Todo movimento parte de onde a câmera está.
- Não inverter a direção no corte.
- Plano fechado: olhos a ~35% da altura, espaço em cima; nunca cortar o topo da cabeça.
- Dois movimentos de escala ao mesmo tempo brigam: uma coisa por vez em cada camada.
- Nunca mostrar a borda do quadro.

## 6. Plano e revisão por número
Movimentos numerados (`cam01`, `cam02`…): o quê, onde (palavra, tempo ou corte), duração, curva, de quanto a quanto. Revisão por número: "cam07 mais lento", "cam05 tira". Cada movimento visível vira um **evento de som** (ver `09-som.md`).

## 7. Render ou pós
- No render do insert: câmera interna, profundidade de campo, desfoque de movimento, brilho, partículas.
- Na pós (no DaVinci, com marcador): o look do vídeo inteiro (grão, lente, glitch, desfoque do fundo sob uma ênfase). Assim não soma em dobro e continua ajustável.

## 8. Higgsfield (só quando a edição pedir)
Para narração, imagem, B-roll, objeto animado, trilha e efeito que o material não tem. Antes de gerar: dizer o que vai gerar e quantos créditos custa, e esperar o ok. Nunca inventar depoimento, aluno ou resultado; em saúde, estética e educação, imagem gerada nunca aparece como se fosse real.

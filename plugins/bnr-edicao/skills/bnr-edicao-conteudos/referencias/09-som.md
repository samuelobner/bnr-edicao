# 09 · Som: efeitos, trilha e mixagem

O som entra por último, sobre corte, motion e câmera já travados. Motion sem efeito sonoro parece amador; efeito demais cansa. Tudo aqui é ponto de partida: densidade, peso e sons preferidos são do editor (`estudio.md`).

## 1. Princípios
1. **O som segue o que se vê.** Evento visível pede som; o que não aparece, não. Jump cut que é para ser invisível: sem som. Corte sob tela cheia: sem som.
2. **Toda entrada e saída de animação tem som** (whoosh, pop, swish), alinhado ao movimento.
3. **Um protagonista por momento:** uma camada principal por evento; no máximo 3 camadas (principal, grave por baixo só nos momentos fortes, apoio como riser/whoosh que leva ao impacto).
4. **Antecipação e resolução:** riser termina no evento e corta seco; um respiro de ~0,5 s sem outros sons antes do impacto deixa ele mais forte.
5. **Escalada:** o maior impacto do vídeo vai no ápice (a revelação, a frase-chave). No corpo, nada maior que isso.
6. **Sincronia:** impacto no quadro do evento; whoosh com o **pico** no quadro da troca/chegada (não no primeiro quadro do movimento); pop, clique e ding começam no evento. Um quadro adiantado às vezes casa melhor com a percepção.
7. **Combina com o material:** grande e lento → whoosh grave e longo; pequeno e rápido → som curto e agudo; tecnologia → glitch/interface; dinheiro → moedas; check → ding.
8. **Variação:** não repetir o mesmo arquivo em ~20 s.

## 2. Níveis de partida (ajustar para nunca disputar com a voz)
| Som | Nível |
|---|---|
| Passagem/whoosh grande | −15 a −20 dB |
| Swish rápido | −21 a −24 |
| Baque/hit | −11 a −17 (−12 só na revelação) |
| Pop (selo, cartão) | −16 a −17 |
| Clique | −14 |
| Moedas | −12 |
| Contagem digital | −22 a −24 |
| Riser (1 s antes da revelação) | −20 |
| Sininhos / pad da assinatura | −9 a −15 |
| **Trilha** | ~15 dB abaixo da voz, abaixando na fala: −25 (conteúdo), −27 (depoimento) |
| **Mestre** | **−14 LUFS** (medir em duas passadas) |
Referência de trilha usada pela BNR: −26 dB, fade de entrada 18 quadros e saída 66, terminando com a assinatura.

## 3. Biblioteca
- Uma pasta curada por categoria (whoosh, impacto, grave, riser, pop, clique, glitch, interface, moedas, ding, pad…). O caminho fica no `estudio.md`.
- Para cada som vale saber a duração útil e o **tempo até o pico** (um whoosh com pico em 0,4 s começa 0,4 s antes do evento). Um script pode medir e gerar um índice da pasta.
- Faltou som? Não force um ruim: use o melhor possível, deixe sem, ou gere (Higgsfield, com ok e custo dito). Anote numa lista de sons que faltam.
- Confira a licença de uso de cada pack.

## 4. Música oficial e trilha
- Trilha de fundo: decida com o editor se a skill escolhe ou se ele escolhe. Escolher música bem é difícil de automatizar.
- Quando a **música final/oficial** chega para substituir uma provisória: colocar na **A2** sincronizada com a provisória, mutar a provisória e **mantê-la na timeline** (nunca substituir nem apagar).
- Fades curtos em todo clipe de áudio para tirar estalos: crossfade de ~2 quadros nas junções entre takes; 1 quadro no começo e no fim da voz e de cada efeito.

## 5. Plano e revisão por número
Rascunho com cada som numerado (`sfx01`…): evento, camada, arquivo, alinhamento (pico, início ou fim) e nível. Revisão por número: "sfx12 mais baixo" (−3 dB), "sfx05 tira", "troca o sfx07", "sfx03 um quadro antes". Se o editor ajustar o nível direto no DaVinci e aprovar assim, anote a diferença como aprendizado.

## 6. O que o Claude não faz
Ouvir a mixagem como um ouvido humano. Ele mede (LUFS, picos, sobreposição) e confere tempos; o editor dá o play e aprova.

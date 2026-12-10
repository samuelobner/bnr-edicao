# 03 · Corte de fala

O primeiro corte limpo: escolhe os takes, tira erros, falsas largadas e pausas. Sem zoom, motion ou efeito. É a base que o editor aprova antes de qualquer acabamento.

## 1. Como decidir
- **Leia por frase, decida por frase.** Escolhe e descarta entre ideias e takes, nunca no meio de uma frase.
- **Pausas:** corta as consideráveis. Quanto ar fica é do estilo do editor (anote no `estudio.md`).
- **Hesitações** ("ééé", "hum", "tipo"): corta só quando estiver isolada por silêncio dos dois lados e for longa. A colada na fala fica: pela transcrição não dá para saber se o corte ficaria estranho; quem julga é o editor.
- **Ordem:** a gravada. Reordenar, só sugerir, e só se for forte (uma frase de impacto que funcionaria muito melhor no começo, como gancho).
- **Na dúvida, não corta e marca.**

## 2. Bordas do corte
- **Cortar no silêncio**, com respiro: ~4 quadros antes da primeira palavra e ~9 depois da última (a 29,97). Ajustar pelo **nível do áudio**, não só pelo tempo da palavra transcrita.
- O fim de frase é onde mais se erra: a última palavra é comida com facilidade. **Depois de cortar, transcreva o corte de novo e confira que nenhuma palavra sumiu, principalmente a última de cada trecho.**
- Muleta curta que a transcrição não escreveu aparece como energia colada na palavra de borda: mantenha e marque para o editor conferir.
- Nunca reajuste bordas de cortes que voltaram ajustados pelo editor: o acerto dele vale mais.

## 3. Disfarçar emenda (fala para a câmera)
- Alternar o enquadramento a cada corte (ex.: 100% e 112%, ou o do editor) para o jump cut virar troca de plano.
- O primeiro segmento e um assunto novo começam no plano aberto.
- Se dois cortes seguidos ficam com quase o mesmo enquadramento (menos de ~5% de diferença), avise.

## 4. Marcadores (na timeline, não só no chat)
Cor fixa para os do Claude; os do editor são de qualquer outra cor e, na volta, viram instrução.
- **take:** havia outro take bom; diga onde está.
- **hesitação:** pensou em cortar e não cortou.
- **sugestão:** reordenação, trecho que dá gancho.
- **alerta:** técnico (sync duvidoso, transcrição ruim no trecho, palavra possivelmente comida).

## 5. Na timeline
- Nada destrutivo: o que sai fica **desativado**, não apagado. Cada clipe aponta para o arquivo inteiro.
- **Take ativo nunca tem corte no meio** no final da edição: pedaços consecutivos do mesmo take (mesmo arquivo, mesma trilha, fonte contínua) viram um clipe só antes do zoom dinâmico e da estabilização; senão o zoom reinicia e a estabilização muda de lógica no ponto do corte.
- Depois de juntar: zoom dinâmico e estabilização (modo tradução) nos takes ativos é o padrão BNR de finalização. A API do DaVinci não escolhe o modo da estabilização: deixe essa parte para o editor ou confira um clipe no Inspector antes de aplicar em lote.

## 6. Resumo para o editor
Duração do bruto → duração do corte · quantos marcadores e de que tipo · o que for realmente importante · onde está. Os ajustes do editor valem mais; se um ajuste dele contradiz algo que o Claude afirmou, reconheça.

**Depois de aprovado, o corte trava.** Se mudar depois do motion ou da câmera, avise o que precisa ser recalculado.

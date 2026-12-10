# 06 · Aftermovie, cobertura de evento e bastidores

Aftermovie é edição de **olho e de música**: muito material de várias câmeras e dias, cortes no ritmo da trilha, momentos que só o editor sente. Por isso, aqui o Claude **não edita o aftermovie**: ele faz o trabalho braçal da decupagem e prepara a mesa para o editor cortar mais rápido e com mais segurança. Vale também para making of, cobertura de evento e vídeo de bastidores.

## O que o Claude faz e o que fica com o editor
| Claude (sugestão, com ok) | Editor |
|---|---|
| Inventário do material por dia, câmera e horário | Escolher a trilha e o tom |
| Timeline de decupagem com tudo na V1, cor por dia | Decidir os momentos que contam a história |
| Folhas de contato e nota de cada clipe | O corte no ritmo da música |
| Marcar takes com erro (foco, tremido, escuro, equipe no quadro) | Speed ramp, câmera lenta, transições de efeito |
| Sugerir os melhores momentos por categoria e uma V2 sugerida | Aprovar ou trocar cada sugestão |
| Marcar as batidas da trilha na timeline | Cor e look final |
| Achar e transcrever falas, cortar os acertos | Escolher quais falas entram |
| Legendas e títulos com fundo transparente, na timeline dele | Ajuste fino e texto atrás da pessoa (máscara) |
| Cartelas de nome a partir de uma lista oficial | Criar a primeira cartela como modelo |

## 1. Inventário e organização
- Arquivos por **dia, câmera e horário** (metadado de gravação). Material de vários dias: uma cor de clipe por dia.
- Se houver programação do evento (PDF, planilha), cruzar horários com o material: "palestra X — 14:00 a 14:40 — câmeras A e B". Isso vira o índice do aftermovie.
- Montar (com ok) uma **timeline de decupagem** com todo o bruto na V1, em ordem cronológica, e a cor por dia.

## 2. Decupagem visual (o grosso do trabalho)
Para cada clipe: folha de contato + nota + categoria. Critérios em `02-decupagem-e-analise-de-takes.md` (o que é erro, o que não é, movimento de câmera).
**Categorias sugeridas** (ajuste ao evento):
- **abertura/estabelecimento:** fachada, drone, ambiente vazio, montagem;
- **público e reação:** gente chegando, rindo, aplaudindo, celular filmando;
- **palco/ação principal:** palestrante, artista, momento-chave;
- **detalhes:** mãos, objetos, crachá, comida, luz, decoração;
- **gente com gente:** abraço, conversa, brinde, foto em grupo;
- **movimento bonito:** gimbal entrando, drone revelando, transição natural;
- **fala aproveitável:** depoimento, frase marcante no palco.
Cada clipe recebe nota 0–3 (0 = não usar, 3 = ouro) e o trecho bom (entrada e saída). **Em movimento de câmera, o trecho bom vai do início ao fim do movimento**, sem a inversão.

Mostre uma amostra de 10–15 clipes avaliados antes de rodar no resto. O editor calibra.

## 3. Marcar na timeline (com ok)
- **Marcadores** nos trechos nota 3 e 2, com a categoria no nome; cor fixa para os do Claude.
- Opcional: subir os trechos nota 3 para a **V2** (método BNR), cortados do início ao fim do momento bom, sem apagar nada da V1.
- Uma lista na ficha com os 20–40 melhores momentos, por categoria, com tempo e arquivo.

## 4. A trilha e as batidas
Quando o editor escolher a música:
- Achar o tempo (BPM) e as batidas fortes (análise de áudio) e marcar como marcadores numa trilha da timeline: tempo forte, entrada do refrão, quebras, final.
- Sugerir a estrutura em blocos casada com a música: abertura (estabelecimento) → ganho de energia (público, detalhes) → ápice no refrão (palco, gente com gente) → respiro → final (fala marcante ou momento-símbolo) → assinatura.
- **O corte em si fica com o editor.** O Claude pode propor uma primeira distribuição de trechos por bloco, sempre como sugestão.

## 5. Falas no aftermovie
- Transcrever as falas aproveitáveis, cortar só os acertos e levar para a V2.
- Corrigir nomes cruzando com a lista oficial (programação, inscritos, PDF de apresentações). Trecho com dúvida genuína: marcador vermelho "REVISAR", nunca chutar.

## 6. Legendas, títulos e cartelas (dentro do DaVinci)
- No aftermovie o editor quer **ajustar à mão**: legendas e títulos vão como clipes com **fundo transparente**, um por linha, colocados direto na timeline dele em trilhas acima (ver modo B em `08-legendas-e-motor.md`). Sem duplicar a timeline.
- Legenda nativa do DaVinci (que o editor corrige sozinho) é boa para rascunho; para trocar texto por script, gerar o SRT corrigido e reimportar.
- **Cartelas de nome:** o editor cria a primeira como modelo; o Claude replica para a lista de pessoas (nome e função de uma fonte oficial), com cada uma no tempo da pessoa.
- Texto atrás da pessoa: o editor faz com máscara (Magic Mask) se quiser.

## 7. Entrega da decupagem
Resumo: quantos clipes, quantos aproveitáveis por categoria, os 10 melhores com tempo, o que faltou cobrir (ex.: "não há plano aberto do dia 2"), dúvidas. Em seguida o editor corta. Depois do corte dele, a skill volta para som, legenda, conferência e entrega (`09`, `08`, `11`).

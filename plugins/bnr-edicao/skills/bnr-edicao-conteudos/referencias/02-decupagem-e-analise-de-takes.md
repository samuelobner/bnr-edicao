# 02 · Decupagem e análise de takes

A decupagem decide o que existe e o que presta. É onde se ganha (ou se perde) o vídeo: um take ruim que passa aqui chega ao cliente. Este arquivo junta o método de decupagem da BNR com o que se aprendeu analisando milhares de takes em DVDs multicâmera, adaptado para conteúdo, depoimento e evento.

**Princípio:** o trabalho é **mascarar os erros e amplificar os acertos**. Existe o ideal (nenhum erro no ar) e se luta por ele; mas se um take com defeito é o único que salva uma fala ou um momento, ele vai, e o editor decide.

## 1. Inventário (antes de olhar qualquer imagem)
Por arquivo (ffprobe, ou propriedades no DaVinci): duração, resolução, fps, codec, se tem áudio, data/hora de gravação, câmera (pelo nome do arquivo).
- **Alertas:** fps diferente entre câmeras (ex.: 23,976 numa timeline de 29,97), taxa variável (gravação de tela, celular), arquivo sem áudio, arquivo corrompido, resolução fora do padrão.
- **Ordem:** pela data/hora de gravação; sem metadado, pelo nome.
- **Câmera pelo nome:** cada marca tem um padrão (ex.: `C0###` Sony, `MVI_` Canon, `DSCF` Fuji, `DJI_` drone/Osmo, `A0##_` Blackmagic). Arquivo com nome de pessoa ou de rig costuma ser câmera de operador. Anote o padrão de cada câmera no `estudio.md`.
- **Arquivos sequenciais da mesma câmera** são momentos diferentes, nunca simultâneos.
- Se o editor já sincronizou e organizou uma timeline de decupagem, **ela é a verdade**: ler a posição dos clipes lá e não refazer a sincronia "para conferir".

## 2. O método BNR na timeline (V1 → V2)
1. **Todo o bruto na V1**, em ordem, como reserva. Nada é apagado.
2. **Os trechos bons vão para a V2**: takes bonitos e aproveitáveis; nas entrevistas e falas, **só os acertos**, sem erro.
3. **Cor por dia ou período** nos clipes (sugestão: laranja = dia 1, amarelo = dia 2…). Anote a legenda de cores na ficha.
4. No fim, **só a V2 vai para a timeline principal**. O resto da V1 fica como reserva para trocas.
5. Se o editor já fez a correção de cor nos clipes, **não mexa** e leve os clipes com a cor junto (copiar da timeline, não reimportar do media pool).

O Claude pode fazer os passos 1 e 3 sozinho e **propor** o passo 2 (marcadores ou uma V2 sugerida), com o ok do editor antes de mexer na timeline.

## 3. Olhar de verdade (quadros, não nome nem duração)
- **Uma folha de contato por clipe** (começo, meio, fim; ou um quadro a cada 1–2 s em clipes longos) basta para escolher. Não exportar centenas de quadros em várias passadas.
- **Tira densa** (um quadro a cada 6–12) só onde houver movimento de câmera perto de um possível corte.
- Mostre uma **amostra** da análise ao editor (5–10 clipes) antes de rodar no material inteiro. Ele calibra o critério ("esse tá bom, pode usar").
- Para fala: transcrição por frase + nível da voz. Para o resto: quadros.

## 4. O que é erro de verdade (e o que não é)
**Erro (só vai ao ar se for o único jeito de salvar o momento):**
- fora de foco no assunto, ou foco "respirando" (procurando);
- escuro demais ou estourado sem recuperação;
- tremida forte que não estabiliza;
- operador, equipe, tripé, luz ou microfone no quadro;
- alguém tampando a lente ou o assunto;
- jump cut (o mesmo plano cortado para ele mesmo com salto);
- pedaço solto menor que ~0,5 s entre dois cortes;
- na fala: gaguejo, palavra errada, recomeço, risada fora de hora, barulho forte por cima.

**Não é erro (e muitas vezes é o melhor plano):**
- público em primeiro plano, pessoa filmando com celular, cabelo ou chapéu passando na frente da lente, mesmo desfocados: valem como plano de público ou como transição natural;
- plano que começa tampado e revela o assunto (funciona como transição);
- um pouco de imperfeição de câmera na mão, que dá vida.

Erro é o que **atrapalha o assunto do plano ou mostra a produção**.

## 5. Movimento de câmera (gimbal, tele, câmera na mão, drone)
Todo movimento tem **início e fim**. O gimbal avança até o limite e começa a recuar; a tele faz pan, tilt e zoom com o mesmo desenho.
- **Aproveitar do quadro inicial ao final do movimento.** Entrar quando ele começa, sair quando termina. É isso que dá cara profissional.
- **Nunca mostrar a quebra:** o recuo/inversão quando o operador chega no limite, a reacomodação do enquadramento, o tranco de recomeço. Se o plano continua bom depois da inversão, cortar antes dela e voltar já no movimento novo.
- **Exceções:** o corte no meio do movimento casa com a batida da música; ou nenhum outro take cobre aquele momento.
- **Como achar:** tira densa do clipe; marcar trechos de movimento contínuo e os pontos de parada/inversão (o assunto crescendo/diminuindo, o fundo correndo para um lado e depois para o outro). Esses pontos entram na grade de corte junto com as pausas da fala.

## 6. Continuidade (quando dois takes vão um depois do outro)
Confira **corte a corte**, olhando o último quadro do que sai e o primeiro do que entra:
- posição da pessoa (onde está, perto de quem);
- mão do microfone / objeto na mão;
- direção do olhar;
- postura (sentado / em pé);
- figurino, cabelo, luz do ambiente.
Casou → corte direto. Não casou → um plano de apoio no meio (detalhe, público, B-roll) ou segurar um take só. Não proíba por atacado; confira cada caso. E **conte com verdade**: antes de afirmar "nenhum corte quebra continuidade", reconte no plano final.

## 7. Takes de fala (entrevista, apresentador, depoimento)
- **Ache as tentativas:** frases repetidas ou parecidas, recomeços, frases abandonadas, "pera", "de novo", "valendo". Espere várias tentativas por trecho.
- **Escolha, nesta ordem:** (1) o que o editor ou a nota falada na gravação indicar; (2) o último take completo, que costuma ser o mais solto; (3) se o último tropeçou e um anterior está limpo, o anterior.
- O Claude escolhe pelo **texto e pelo quadro**, não pela emoção da voz. Com dois takes bons e escolha difícil: escolhe um e **marca o outro** (marcador na timeline, com o tempo).
- **Antes de descartar uma frase como incompleta**, procure outro take dela que a transcrição tenha perdido: trecho com som e sem palavra transcrita.

## 8. Transcrição: confiar, mas conferir
- Erra **nomes** (marcas, pessoas, termos técnicos): passe a lista de nomes do briefing como contexto e confira a grafia pelo roteiro. O roteiro serve só para a grafia; **nunca troque o que foi falado pelo que estava escrito.**
- Erra **tempos**: palavras com 0 quadro, ou uma palavra curta esticada por segundos (sobretudo a primeira depois de uma pausa e a última do arquivo). Palavra com mais de ~1,5 s não é confiável: confira pela energia do áudio.
- **Engole takes repetidos:** junta duas tentativas numa frase só, ou some com uma. Procure trechos com energia de voz e sem palavra e retranscreva só esses trechos, sem contexto inicial.
- Grave a transcrição por frase (com tempo e pausas marcadas) na pasta do projeto: é o que as próximas etapas leem.

## 9. Saída da decupagem (na ficha)
- Lista de clipes/trechos aproveitáveis com: arquivo, início, fim, o que é, nota (0–3) e motivo em poucas palavras ("tele fechado, foco ok, olhar para câmera").
- Lista do que **não** usar e por quê (curta).
- Dúvidas para o editor, cada uma com o tempo do trecho.
- Na timeline (com ok): marcadores com cor fixa para os do Claude (dúvida de take, erro, sugestão), ou a V2 sugerida.

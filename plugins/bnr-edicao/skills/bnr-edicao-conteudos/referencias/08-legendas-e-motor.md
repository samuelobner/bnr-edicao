# 08 · Legendas animadas e o motor de render

Padrão de legenda premium da BNR, aprovado em projetos reais de conteúdo e depoimento, e o motor (em `scripts/`) que renderiza esse padrão. **Mostre sempre uma amostra de 5–15 s e espere o ok antes de aplicar em tudo.**

## 1. O que passa amadorismo (evitar)
- Legenda padrão do editor de vídeo ou caixinha atrás de cada frase que "cresce e some".
- Mesma animação, mesmo lugar e mesmo tamanho o vídeo inteiro.
- Título cobrindo o rosto, letra cortada na borda, assinatura cobrindo a última fala.

## 2. Regras de ouro
1. **1 a 3 palavras por vez**, trocando no ritmo da fala.
2. **Dois níveis:** linha pequena (sans bold, ~58 px em base 1080) + **palavra-chave grande** (serifada itálica 150–180 px) ou sans black para números e revelações.
3. **Sem caixa.** Separação por brilho e sombra:
   - cena clara → texto escuro com brilho claro suave;
   - cena escura ou mista → texto claro com halo escuro largo + sombra curta.
   Escolha pela cena; fonte escura sem halo some em cabelo/roupa preta, legenda clara some em parede branca.
4. **Largura:** nada passa de ~920 px (base 1080). O motor reduz a fonte sozinho.
5. **Posição:** na altura do tronco/quadril (y ≈ 1230–1500 em 1080x1920), fora do rosto e acima da interface do Instagram.
6. **Uma ênfase a cada 2–4 s.** Linhas antigas do mesmo bloco escurecem para ~42% quando a nova entra.
7. **Revelação:** palavra gigante **atrás da pessoa**, posicionada onde a pessoa não cubra a palavra inteira (mover para o lado livre ou dividir em duas linhas).
8. **Números:** contagem rápida (0 → valor) e carimbo com tremor.
9. **Cores e fontes = as da marca do cliente** (`paleta.json`). O padrão do motor ("espresso e dourado") é só exemplo de formato.

## 3. Dois modos de entrega
**A. Vídeo pronto** (conteúdos e depoimentos entregues como MP4): o motor compõe base + legenda + câmera + grão + som e gera o arquivo final. A legenda fica queimada: troca de palavra = refazer aquele vídeo (~5 min).
**B. Dentro do DaVinci** (aftermovie, longos, e sempre que o editor quiser ajustar à mão): cada linha de legenda vira uma sequência PNG com fundo transparente (`scripts/overlay.py`), um clipe por linha, importada como image sequence e colocada em trilhas acima (V5, V6, V7…), **direto na timeline do editor, sem duplicar**. Efeitos sonoros numa trilha de áudio nova.

Pergunte qual modo o editor prefere e anote no `estudio.md`. Quem gosta de corrigir texto sozinho prefere o B (ou a legenda nativa do DaVinci como rascunho).

## 4. O motor (`scripts/`)
Dependências: Python 3, `pillow`, `numpy`, `ffmpeg`; para texto atrás da pessoa, `rembg` + `onnxruntime`.

**Pasta de trabalho** (variável `BNR_WORK`, ou a pasta atual): `base.mp4` (o corte limpo), `paleta.json`, `fonts/` (as fontes da paleta; Google Fonts como Montserrat e Playfair Display funcionam), `logo.png` (para a assinatura), `sfx/` (os efeitos usados) e um `cfg_<nome>.py` por vídeo.

**Modo A, passo a passo:**
1. Avisar antes de mexer na timeline. No DaVinci, desativar **clipes** (não trilhas) de assinatura, trilha, efeitos e grafismos antigos; renderizar a **base limpa** (4K para conteúdo vertical, 1080x1920 para depoimento) numa pasta de trabalho; reativar tudo e salvar.
2. Trazer base, logo, fontes e efeitos para a pasta de trabalho.
3. Escrever o `cfg_<nome>.py` (modelos em `exemplos/`): elementos com tempos tirados da transcrição **e da energia do áudio** (o início real da palavra pode vir ~8 quadros antes do que a transcrição diz), câmera, impactos, flashes, perda de cor, contagem, efeitos, `nfoot` (quadros da base), `sig` (logo logo após a última fala) e `total` (= sig + 74).
4. `python3 scripts/run.py <nome> matte` (recorte da pessoa, só nos quadros com texto atrás), depois `python3 scripts/preview.py <nome> q1,q2,...` e **conferir os quadros-chave** antes do render.
5. `python3 scripts/run.py <nome> all`. Em 4K, no máximo 2 processos ao mesmo tempo (memória). Bitrate fixo (~45M em 4K, ~16M em 1080): com grão, CRF gera arquivo de centenas de MB.
6. Conferir o arquivo final: quadros-chave, −14 LUFS, assinatura depois da fala.
7. Versão nova (v2, v3) na pasta de finalizados do cliente.

**Tipos de elemento no cfg:** `S` linha pequena · `K` palavra-chave serifada · `N` número/revelação (com `behind=True` vai atrás da pessoa) · `P` selo (pill) · `CARD` cartão de identificação do depoimento. Campo `g` agrupa linhas do mesmo bloco. Câmera: lista de `(quadro_ini, quadro_fim, escala_ini, escala_fim, modo)` com modos `io`, `punch`, `snap`.

**Modo B:** escrever `ov_<nome>.py` (modelo em `exemplos/ov_exemplo.py`) e rodar `python3 scripts/overlay.py <nome>`. Sai uma pasta por linha + `manifest.json` (início e quadros de cada linha) + um zip. No DaVinci: `MediaPool.ImportMedia([{FilePath: '<linha>_%04d.png', StartIndex, EndIndex}])` e `AppendToTimeline` na trilha e no quadro certos.

## 5. Ritmo de um conteúdo (receita aprovada, valores de partida)
Gancho em 2 níveis → palavra forte com punch-in (100 → 116% em 4 q) + flash 2 q + impacto → dado/selo → suspense (aproxima devagar + perde cor + riser) → revelação atrás da pessoa com impacto forte → assinatura depois da última fala (crossfade com brilho, logo sobre fundo liso).
Sempre: tremor de mão sutil, grão leve (σ ≈ 4), vinheta leve.

## 6. Depoimento (prova social)
Na íntegra · cartão de vidro claro na abertura (tipo · curso/evento, nome em serifada itálica se souber, "Aluna de…") · legenda limpa de 1 linha · trechos fortes em serifada itálica · sem flash, sem impacto, tremor quase zero (`shake` ~0,35), aproximações lentas (~4,5% por frase), trilha ~−27 dB, só um pop no cartão e o pad da assinatura. Gerador de exemplo: `exemplos/mk_dep.py`.

## 7. Armadilhas que já aconteceram
- O motor compõe a pessoa a partir de uma **cópia** do fundo antes de desenhar o texto; senão o texto "atrás" sai na frente.
- Fonte sem o caractere (ex.: "₂" em algumas serifadas): trocar por "2" na fonte que não tem.
- Acento no texto mandado por script ao DaVinci pode corromper: mandar em hex e decodificar no script.
- Legenda nativa/SRT: o script não edita o texto; gerar SRT corrigido e reimportar (apagar só a trilha de legenda antiga que o próprio Claude criou, com ok).
- Arquivo maior que o limite de transferência para o PC (~25 MB por arquivo em algumas ferramentas): `scripts/pack.py arquivo TAG` divide em partes; juntar no PC com Python (pelo conector do DaVinci ou pelo terminal) e **conferir o MD5**. Sequência PNG: zipar sem compressão, mandar em partes e extrair no PC.

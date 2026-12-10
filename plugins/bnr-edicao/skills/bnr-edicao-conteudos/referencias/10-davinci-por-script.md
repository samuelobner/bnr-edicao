# 10 · DaVinci Resolve por script (o que funciona e as armadilhas)

Para quando o Claude mexe no DaVinci pelo conector (scripts Python da API do Resolve). Tudo aqui aconteceu de verdade em projetos da BNR. Confira a versão do Resolve: algumas chamadas mudam entre versões.

## Cuidados gerais
- **Avisar antes de mexer** e ter o ok. Testar em **timeline duplicada** antes de mexer em lote ou em Fusion. Salvar o projeto a cada etapa importante (já travou): `resolve.GetProjectManager().SaveProject()`.
- Nunca apagar timelines, bins ou clipes do editor. Para revelar/esconder, `SetClipEnabled(True/False)`; `DeleteClips` só para desfazer algo que o próprio Claude criou.
- `DeleteClips` e `SetClipEnabled` só funcionam na timeline **atual**: `SetCurrentTimeline` antes e conferir depois. Uma vez o `DeleteClips` apagou clipe de outra timeline porque a atual não era a esperada.
- Chamadas ao computador caem em ~60 s: laços com guarda de ~45 s; processar poucas timelines por chamada. Script que estoura o tempo pode continuar rodando: consultar antes de reenviar.
- Guardar planos e resultados intermediários numa pasta do projeto no disco do editor (o espaço na nuvem pode sumir se a sessão cair).
- Restaurar no fim a timeline atual e as configurações de render; limpar temporários (timeline, pasta, job, preset).
- Acentos podem quebrar o retorno ou corromper texto: converter com `.encode('utf-8','replace').decode()` ou mandar o texto em hex e decodificar no script.

## Posicionar e cortar
- Colocar clipe: `MediaPool.AppendToTimeline([{mediaPoolItem, startFrame, endFrame, trackIndex, recordFrame, mediaType}])` (`mediaType` 1 = vídeo, 2 = áudio; `endFrame` inclusivo).
- **`InsertFusionTitleIntoTimeline` e `InsertFusionCompositionIntoTimeline` fazem INSERT com ripple em todas as trilhas** (empurram tudo, até a legenda). Não usar na timeline do editor; montar títulos em timeline separada, ou inserir depois do fim de tudo e mover com `SetPosition`, conferindo antes/depois.
- **Não há lâmina na API.** Para cortar: encurtar o item (`SetRightOffset`) e anexar o resto com `AppendToTimeline`, depois passar a cor (`original.CopyAttributes([novo], {"colorCorrection": True})`, na página Edit). Testar num item, conferir início/fim/fonte e cor, depois em lote. Se não fechar, pedir ao editor para passar a lâmina.
- `SetRightOffset(x)`: x = quanto sobra de fonte à direita; **estender = diminuir**. O vizinho é sobrescrito.
- `SetPosition({trackIndex, startFrame})` move para outra trilha mantendo cor e propriedades.
- `AddTrack('video')` só acrescenta no topo.
- Fontes com fps diferente da timeline: 23,976 numa de 29,97 → a fonte avança 0,8 quadro por quadro. Comprimento de peça: `ceil(0,8·L)` (com `round` sobram buracos de 1 quadro). 23,976 em 24 → razão 0,999, mesma lógica.
- Mover um corte de lugar: ajustar **todas** as trilhas com item começando ou terminando ali; senão aparece flash de outra câmera.

## Ler o que está visível
- A camada visível num quadro é o item **ativo da trilha mais alta** que cobre aquele quadro.
- Para medir ritmo ou comparar versões, monte a camada visível só com itens de câmera (sem títulos e logos).
- Antes de dizer "está igual", compare a camada visível (nome + posição de fonte) entre original e cópia em amostras.

## Ver e ouvir
- Quadros: `timeline.ExportFrame` / `item.ExportFrame` (em versões recentes podem devolver nulo; usar a ferramenta de miniaturas do conector, `get_thumbnails`, por clipe ou pela timeline). Exportar duas vezes se o quadro voltar atrasado. `ExportFrame` respeita trilhas desligadas (saem quadros pretos).
- Transcrição: `MediaPoolItem.TranscribeAudio()` + `GetTranscription()` (pode falhar em alguns projetos; tenha um plano B com transcrição própria).
- Voz isolada por render de áudio: `SetVoiceIsolationState`, render "Audio Only" com preset de backup, depois restaurar.

## Render
- Ler a fila do editor com `GetRenderJobList()` e **replicar a configuração** que ele já usa, não reinventar.
- `SetRenderSettings({SelectAllFrames, TargetDir, CustomName, FormatWidth, FormatHeight, FrameRate})` → `AddRenderJob()` → `StartRendering(ids)`.
- **O render usa o estado das trilhas na hora de renderizar**, não na hora de enfileirar.
- Render que sai só com áudio: trocar de página antes de renderizar.
- H.264 do DaVinci sai ~10 Mbps mesmo em "Best" (o número de qualidade é ignorado): para entrega exigente, outro codec ou o motor desta skill.
- `SetTrackEnable` pode falhar sem erro e o render de áudio ignora trilha desativada: para tirar algo do render, desativar os **clipes** e reativar depois.
- O Claude não é avisado quando o render termina: pedir ao editor para olhar a fila.

## Timeline e projeto
- `CreateEmptyTimeline` ignora resolução personalizada: **duplicar** uma timeline do projeto e limpar. Timeline nova copia resolução e fps da timeline de referência.
- `DuplicateTimeline` já se comportou estranho: conferir contagem de timelines e `GetUniqueId()` depois.
- Comparar resolução e fps de todas as timelines antes de montar a versão final (timeline criada com o padrão do projeto pode sair em outra resolução).
- Contar clipes com `DynamicZoomEnabled` é um jeito rápido de saber se uma timeline já foi finalizada.

## Imagens e títulos
- Still (PNG) do media pool: `AppendToTimeline` coloca 150 quadros; ajustar com `SetRightOffset`.
- Image sequence com alfa: `MediaPool.ImportMedia([{FilePath: 'nome_%04d.png', StartIndex, EndIndex}])` + `AppendToTimeline`.
- Fades: `item.SetFades({"FadeIn": n, "FadeOut": m})`. Transição: `item.AddTransition({...})`.
- Conteúdo de título Fusion: `ExportFusionComp` / `ImportFusionComp`. Transição Fusion personalizada não exporta.

## Páginas
- Edit: `CopyAttributes`. Color: `ExportLUT`, `GrabStill`, aplicar DRX. `OpenPage(...)` e esperar ~1 s.
- Estabilização: `Stabilize()` não deixa escolher nem ler o modo: deixar com o editor.

## O que ainda não dá
Escolher o modo de estabilização; ler o conteúdo de transições personalizadas; ouvir e julgar a mixagem; saber sozinho quando o render terminou.

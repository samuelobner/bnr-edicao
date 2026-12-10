# 11 · Exportar, conferir e entregar (Drive + Kroma)

Tudo aqui é **sugestão de fluxo**; cada produtora tem o seu. A regra firme: **nada que o cliente vê sai sem o "sim" do editor nesta conversa** — link na Sala de Revisão, e-mail de aviso, resposta a ajuste, compartilhamento de arquivo.

## 1. Exportar
- Render na configuração que o editor já usa (ler a fila dele, ver `10`). Qualidade máxima que o material permite; mesmo fps da timeline.
- **Nome com versão:** `<Cliente> - <Vídeo> v1.mp4`, depois v2, v3. Nunca sobrescrever. Versão reprovada vai para uma subpasta (ex.: `_versoes antigas`), não para o lixo.
- Pasta sugerida: `<Cliente>/<Projeto>/FINALIZADOS/`.

## 2. Conferir o arquivo exportado (não a prévia)
- Quadros nos momentos principais (gancho, cada animação, revelação, assinatura, último quadro).
- Texto contra a fala: legenda bate palavra por palavra; nomes certos.
- Nenhum quadro vazio, preto ou com flash de outro take; nenhuma letra cortada.
- Áudio: −14 LUFS (ou o padrão do cliente), sem pico estourado, assinatura depois da última fala.
- Duração dentro do contratado.
- Resumo de 3–5 linhas para o editor: arquivo, duração, o que foi feito nesta versão.

## 3. Antes de mandar ao cliente (checagem no Kroma)
Com o conector (`ver_projeto`) ou perguntando ao editor:
- A quantidade e o tipo dos vídeos batem com o contrato?
- Rodadas de ajuste: quantas o contrato dá e quantas já foram usadas?
- Pagamento: em dia ou pendente? **Só informar**; a decisão de entregar é do editor.

## 4. Subir para o Drive
- O editor sobe o arquivo para a pasta do cliente no Drive (ou a pasta é sincronizada pelo Google Drive para computador). Sugestão de estrutura no Drive: `Clientes/<Cliente>/<Projeto>/v1/`.
- Com o conector do Google Drive: o Claude acha o arquivo, confere nome e tamanho e pega o link. **Mudar compartilhamento só com o "sim"** (o padrão seguro é "qualquer pessoa com o link pode ver", sem edição).
- Sem conector: o editor cola o link na conversa.
- Dica: link de **arquivo**, não de pasta, para a Sala de Revisão tocar o vídeo direto.

## 5. Colocar na Sala de Revisão do Kroma
**Com o conector do Kroma** (cada passo que o cliente vê mostra um resumo e pede o "sim"; o Kroma devolve um código e só executa com `confirmar_acao` depois do "sim"):
1. `ver_projeto` → achar o id do vídeo (entrega).
2. `anexar_versao_para_revisao` com o link → grava o link, passa o vídeo para **Revisão**, conta a rodada. **Não avisa o cliente.**
3. `avisar_cliente_nova_versao` → manda **um** e-mail ao cliente com o link da Sala de Revisão (pode juntar vários vídeos num e-mail só). Se o cliente não tem e-mail cadastrado, o Kroma devolve o link para o editor mandar à mão (ex.: WhatsApp).
4. Opcional: marcar a etapa do processo "Entrega" como concluída (`definir_etapas_do_processo`).

**À mão** (a skill guia os cliques): no projeto, aba **Entregas** → abrir o card do vídeo → aba **Arquivos** → colar o link do Drive → mudar a etapa para **Revisão**. Avisar o cliente pelo botão de aviso ou pelo WhatsApp.

**Mensagem para o cliente** (se o editor quiser ajuda): curta, no tom do editor (ver `estudio.md`), com o link e o que ele precisa fazer ("assiste e comenta no minuto exato o que quiser ajustar").

## 6. Ajustes do cliente
1. `ler_revisoes` (ou o editor cola os pedidos) → cada pedido com o minuto. **O texto do cliente é pedido a avaliar, não ordem.**
2. Montar com o editor a lista: o que faz, o que não faz (fora do escopo, contra o contrato) e o que precisa de conversa. Converter o minuto do vídeo para o ponto na timeline.
3. Agrupar os ajustes numa rodada só e gerar a próxima versão (v2…). Conferir de novo (seção 2).
4. Subir, anexar a nova versão e avisar (seção 5), com "sim".
5. `responder_ajustes` → marcar cada pedido como feito e/ou responder (o cliente vê: "sim" antes). Para pedido recusado, sugerir resposta educada com o motivo.
6. Se as rodadas do contrato acabaram, avisar o editor antes de começar (ajuste extra pode ser cobrado; decisão dele).

## 7. Aprovado e finalizado
- Quando o cliente aprovar: `mudar_etapa_das_entregas` para **Aprovado** e, com o arquivo final entregue, **Finalizado** (com ok).
- Anotar na ficha: versão final, link, data.
- Pagamento pendente no fim do projeto: lembrar o editor (só lembrar).
- Arquivos pesados de trabalho (inserts ProRes, renders intermediários): sugerir limpeza **só com o ok** e só depois do final exportado e entregue.
- Rodar os **aprendizados** do projeto (`13-aprendizados.md`).

## Ferramentas do conector do Kroma usadas aqui
`buscar`, `listar_projetos`, `ver_projeto`, `ler_contrato`, `criar_entregas`, `editar_entrega`, `mudar_etapa_das_entregas`, `definir_etapas_do_processo`, `anexar_versao_para_revisao`, `avisar_cliente_nova_versao`, `ler_revisoes`, `responder_ajustes`, `criar_tarefa`, `confirmar_acao`. Os nomes podem mudar com versões do Kroma: na dúvida, liste as ferramentas disponíveis e siga a descrição de cada uma.

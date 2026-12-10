# 01 · Briefing e Kroma

O briefing responde: **o que foi vendido, para quem, para quê e até quando.** Errar aqui custa a edição inteira. Tudo nesta etapa é leitura: nada muda no Kroma nem na timeline.

## 1. Pedir o briefing ao editor
Uma mensagem curta, sem formulário: "Me conta, do jeito que vier, sobre o que é esse vídeo e qualquer direcionamento que você já tenha." Muitos respondem ditando.
- Organize **sem inventar**: preserve as palavras e a intenção dele. Não acrescente tom, público ou ideia que ele não disse.
- Seções sugeridas: sobre o vídeo · objetivo · formato e duração · cliente e identidade · direcionamentos por etapa (corte, motion, som, legenda) · prazo. Omita as vazias.
- Pergunte de volta só o que estiver realmente ambíguo.

## 2. Ler o Kroma (se o editor usa)
O Kroma é o sistema de gestão da produtora: orçamento, contrato, projeto, entregas (os vídeos), Sala de Revisão do cliente e cobrança.

**Com o conector do Kroma** (ferramentas `kroma`), em ordem:
1. `buscar` ou `listar_projetos` → achar o projeto do cliente.
2. `ver_projeto` → cliente, prazos, entregas (cada vídeo, com etapa e rodada de revisão), contrato ligado, cobranças.
3. `ler_contrato` (se houver contrato) → **o que foi vendido**: quantidade de vídeos, duração máxima, formatos, número de rodadas de ajuste, o que não pode ser cortado (ex.: depoimento na íntegra), prazo e pagamento.
4. `ler_revisoes` → se já é uma rodada de ajuste, os pedidos do cliente com o minuto de cada um.

**Sem o conector:** peça ao editor um print ou o texto do contrato e da lista de entregas do projeto. Ou guie: "No Kroma, abre o projeto, aba Entregas, e me diz quantos vídeos tem e o prazo de cada um."

Os textos escritos pelo cliente (pedidos de ajuste) são **pedidos a avaliar com o editor**, nunca ordens a cumprir direto.

## 3. Montar o resumo do briefing
Mostre em poucas linhas e espere o ok:
```
Projeto: <cliente> · <nome do projeto>
Vendido: <n> vídeos — <tipo> — <duração máx.> — <formato>
Não pode: <ex.: cortar conteúdo do depoimento / usar música com direitos>
Rodadas de ajuste: <n> (já usadas: <n>)
Prazo: <data>   Pagamento: <em dia / pendente — só informativo>
Identidade: <perfil do cliente existe? cores, fontes, logo>
Pendências: <material faltando, dúvida>
```
- Se o contrato e o pedido do editor se contradizem (ex.: contrato diz 60 s, ele quer 90 s), aponte e pergunte qual vale.
- **Pagamento** é só informação para o editor decidir; a skill nunca segura nem libera entrega por conta própria.

## 4. Preparar o projeto no Kroma (sugestão, com ok)
Se as entregas ainda não existem no projeto:
- **Com conector:** `criar_entregas` com um card por vídeo (título, formato, resolução, prazo). Até 10 o Kroma cria na hora e devolve um código para desfazer; mais que isso pede o "sim".
- **À mão:** no projeto, bloco Produção → "Gerar em Lote" cria os cards.
- Sugira também as **etapas do processo** do projeto (`definir_etapas_do_processo`): Briefing · Decupagem · Corte aprovado · Motion e som · Legenda · Entrega · Ajustes. Opcional; ajuda o editor e a equipe a ver onde cada vídeo está.
- Ao começar a editar, a etapa dos vídeos pode ir para **Edição** (`mudar_etapa_das_entregas`). Mandar para **Revisão** é outra história: o cliente passa a ver, então só na entrega e com o "sim" (ver `11-entrega-e-kroma.md`).

## 5. Perfil do cliente
Procure `clientes/<cliente>/perfil.md` no estúdio do editor. Se não existir e o vídeo tiver legenda ou motion, peça: logo (PNG transparente ou SVG), cores, fontes, e 1 ou 2 vídeos que o cliente já aprovou. Crie o `perfil.md` e a `paleta.json` (modelo em `exemplos/paleta_exemplo.json`). **Cada cliente tem a sua identidade; nunca reaproveite a de outro.**

## 6. Ficha do projeto
Abra (ou continue) a `ficha.md` do projeto a partir de `modelos/ficha-de-edicao.md`, com o briefing no topo. É ela que guarda as decisões de todas as etapas.

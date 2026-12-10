# 00 · Primeiro uso: ambiente e estúdio do editor

Leia na primeira vez que o editor usar a skill, ou quando faltar alguma ferramenta. Fale como quem ajuda um colega a montar a mesa de trabalho, sem pressa.

## 1. Onde a skill roda
Dois jeitos funcionam. Pergunte qual o editor usa e anote no `estudio.md`.

| Jeito | Como é | Bom para |
|---|---|---|
| **App Claude no computador** (desktop) com uma pasta conectada e o conector do DaVinci | O Claude vê as pastas que o editor liberar e comanda o DaVinci aberto no PC. Contas, transcrição, legendas e render pesado rodam na nuvem do Claude e voltam para o PC. | Quem edita no DaVinci e quer o Claude mexendo na timeline. É o jeito da BNR. |
| **Claude Code** no computador | Terminal do Claude rodando direto no PC, com acesso às pastas. | Quem já usa Claude Code. Render e scripts rodam na máquina do editor. |

Sem o conector do DaVinci, a skill ainda decupa, planeja, faz legendas e entrega arquivos; só não mexe na timeline sozinha.

## 2. Conferir o que existe (sem instalar nada ainda)
- **DaVinci Resolve Studio** aberto. O controle por script externo é da versão Studio (paga); na gratuita, o Claude só consegue entregar arquivos para importar.
- **Conector do DaVinci** no Claude (ferramentas com nome `DaVinci_Resolve`). Teste pedindo o status do Resolve.
- **Pasta conectada:** a pasta de projetos do editor e a pasta do estúdio dele. Peça só as pastas que o trabalho precisa.
- **Conector do Kroma** (opcional, recomendado para quem usa o Kroma): ferramentas com nome `kroma`. Endereço: o Kroma fornece; adicionar em Configurações → Conectores → Adicionar conector personalizado.
- **Conector do Google Drive** (opcional): para achar o arquivo entregue e pegar o link.
- **Higgsfield** (opcional, pago por créditos): narração, imagem, B-roll, ícone animado, trilha e efeito quando a edição pedir. Conector personalizado `https://mcp.higgsfield.ai/mcp`. Sem ele, peça o arquivo ao editor.
- Para o motor de legendas (roda na nuvem do Claude ou no PC): Python 3 com `pillow`, `numpy`, `rembg` e `onnxruntime`, e o `ffmpeg`. Instale só quando for usar e com o ok do editor.

Mostre o que existe e o que falta, numa lista curta. Instale só o que o fluxo dele vai usar, explicando cada instalação em uma frase.

## 3. Criar o `estudio.md` (5 minutos)
Copie `modelos/estudio.md` para a pasta do estúdio do editor (sugestão: uma pasta `BNR Estudio` no PC dele, **fora** desta skill, para não se perder quando a skill for atualizada) e preencha conversando. Uma pergunta por vez, sempre com sugestão:

1. **Como você trabalha hoje?** Onde ficam os projetos, como nomeia as pastas, onde salva os finalizados.
2. **Que tipo de vídeo mais edita?** (reels, depoimento, YouTube, aftermovie…) Isso decide quais partes da skill ele vai usar mais.
3. **Biblioteca de efeitos sonoros:** onde fica e quais são os favoritos. Sem biblioteca, sugira montar uma (ver `09-som.md`).
4. **Assinatura:** tem logo/vinheta no fim dos vídeos? Arquivo e duração.
5. **Formato padrão:** resolução e fps que mais usa; grava em 4K horizontal e entrega vertical?
6. **Usa o Kroma?** Se sim, conecta o conector ou prefere fazer a parte do Kroma à mão (a skill guia os cliques).
7. **Drive:** onde sobem os finalizados e como nomeia as pastas.
8. **Gosto:** o que acha amador, o que acha premium, um ou dois criadores que admira. (Detalhes de estilo e referências: `12-estilo-e-referencias.md`, opcional.)

Mostre o arquivo preenchido e salve. Diga que ele pode mudar quando quiser.

## 4. Pasta sugerida para o estúdio
```
BNR Estudio/
├── estudio.md          o editor: pastas, preferências, conectores
├── aprendizados.md     o caderno (ver 13-aprendizados.md)
├── clientes/
│   └── <cliente>/
│       ├── perfil.md     identidade do cliente: cores, fontes, tom, o que pode e o que não pode
│       ├── paleta.json   cores e fontes para o motor de legendas
│       ├── logo.png
│       └── fonts/
└── referencias/        vídeos de referência (opcional)
```
É sugestão. Se o editor já tem um padrão, use o dele e anote no `estudio.md`.

## 5. Primeiro teste
Proponha um vídeo curto (15 a 60 s, de preferência um que ele já editou à mão) para rodar o fluxo inteiro uma vez. Comparar com a versão dele é o jeito mais rápido de ajustar o `estudio.md`.

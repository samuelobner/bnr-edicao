# 13 · Aprendizados e melhorias para todos

É isto que faz cada vídeo sair melhor que o anterior, e é como o conhecimento de vários editores vira uma skill cada vez melhor.

## 1. O caderno do editor
Durante a revisão, toda correção, elogio ou preferência que vale **para outros vídeos** vira uma linha no `aprendizados.md` do estúdio do editor (modelo em `modelos/aprendizados.md`):
```
- [ ] <etapa> · <o que foi pedido ou aprendido> · <data> · <projeto>
```
- Ajuste só daquele vídeo ("tira essa frase") não entra. Na dúvida, entra com "(talvez só deste vídeo)".
- **Anotar não é mudar.** Nada na skill nem no `estudio.md` muda sozinho.
- No fim do projeto (ou quando o editor pedir "aplica os aprendizados"), o Claude propõe onde cada linha entra: no `estudio.md` (gosto pessoal), no perfil do cliente, ou como **sugestão para a skill** (vale para todo mundo). O editor filtra; o Claude grava e marca: `[x] → estudio.md` ou `[-] só daquele vídeo`.

## 2. O que é pessoal e o que é de todos
| Vai para… | Exemplo |
|---|---|
| `estudio.md` (só deste editor) | "gosto de zoom de 115% no fechado", "minha assinatura tem 3 s" |
| `clientes/<cliente>/perfil.md` | "a marca X usa só azul e branco", "não mostrar rosto de paciente" |
| **Sugestão para a skill** (todos) | "transcrição do DaVinci erra a primeira palavra depois de pausa longa", "no depoimento, pop no cartão a −26 fica melhor" |

Regra prática: se outro editor, com outro cliente, também ganharia com a linha, ela é para a skill.

## 3. Mandar melhorias para a skill (sem perder a autoria)
A skill tem um repositório oficial, mantido pelo autor (Samuel Óbner / BNR Films). Melhorias entram lá e chegam a todos na próxima atualização.
- **Jeito simples:** o editor manda ao Samuel as linhas marcadas como "sugestão para a skill" (o Claude pode juntar num texto curto, com contexto e exemplo).
- **Pelo GitHub** (quem tem acesso ao repositório): abrir uma *issue* com a sugestão, ou uma *pull request* mudando o arquivo da etapa certa. O Claude pode preparar o texto e o lugar da mudança.
- O autor revisa e decide o que entra. Quem contribuiu recebe crédito no `CHANGELOG.md`.

## 4. Atualizar a skill
- Quem instalou pelo repositório recebe a versão nova ao atualizar (ver `COMO-USAR.md`).
- O `estudio.md`, o `aprendizados.md` e os perfis ficam **fora** da pasta da skill, então nada pessoal se perde na atualização.
- Depois de atualizar, vale pedir ao Claude: "o que mudou na skill?" (ele lê o `CHANGELOG.md`).

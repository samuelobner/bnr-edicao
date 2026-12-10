# Como usar a BNR Edição de Conteúdos

Guia para editores. Leia uma vez antes do primeiro vídeo (10 minutos).

## O que é
Uma skill do Claude que ensina a ele **o método de edição da BNR Films**: como decupar, escolher takes, cortar fala, montar legendas premium e motion, colocar som e entregar ao cliente pelo Kroma. Com ela, o Claude trabalha como um assistente de edição que já conhece o jeito certo de fazer, em vez de começar do zero toda vez.

Ela não substitui o editor. **Você continua dono das decisões de gosto**; o Claude faz o trabalho braçal, confere tudo e propõe.

## Onde ela é boa de verdade
| Tarefa | O que o Claude entrega |
|---|---|
| **Decupagem de entrevista e fala** | Transcrição, achar todas as tentativas de cada frase, escolher o take limpo, marcar dúvidas na timeline |
| **Análise de takes** | Folha de contato e nota de cada clipe, marcando foco, tremido, escuro, equipe no quadro, movimento de câmera quebrado |
| **Corte de fala** | Corte no silêncio com precisão de quadro e conferência palavra por palavra (nenhuma palavra comida) |
| **Reels, pílulas e depoimentos** | Legenda animada premium nas cores do cliente, punch, revelação atrás da pessoa, som e mixagem em −14 LUFS |
| **Legendas para ajustar à mão** | Cada linha como clipe com fundo transparente, colocado direto na sua timeline do DaVinci |
| **Vídeo longo (YouTube/curso)** | Corte por blocos, mapa de motion numerado, câmera e som casados com a fala |
| **Aftermovie** | Organização do material por dia e câmera, nota de cada clipe, melhores momentos por categoria, batidas da música marcadas |
| **Entrega** | Conferência do arquivo final, link do Drive na Sala de Revisão do Kroma, leitura e resposta dos ajustes do cliente |

## O que ela não faz (ou faz só com você)
- **Não sente** a música nem a emoção de um take como você. Ela propõe e marca; você escolhe.
- **Não edita o aftermovie por você.** Ela prepara a decupagem; o corte no ritmo da música é seu.
- **Não ouve a mixagem** como um ouvido humano: mede níveis e tempos; quem dá o play e aprova é você.
- **Não escolhe o modo de estabilização** do DaVinci por script, nem sabe sozinha quando o render terminou.
- **Não edita DVD ou show multicâmera** (é outro tipo de trabalho, com outra skill).
- **Não manda nada ao cliente sem o seu "sim"**.

## O que você precisa
- Assinatura do Claude (Pro ou superior) e o **app Claude no computador** (ou o Claude Code).
- **DaVinci Resolve Studio** e o **conector do DaVinci** no Claude, para ele mexer na timeline. Sem isso, a skill ainda decupa, planeja e entrega arquivos para você importar.
- Opcionais: conector do **Kroma**, conector do **Google Drive**, **Higgsfield** (pago por créditos, para gerar narração, imagem e efeitos).

## Instalar
**No app Claude:** baixe o arquivo `dist/bnr-edicao-conteudos.skill` do repositório (ou o .zip da pasta da skill) e adicione em Configurações → Capacidades/Skills → enviar skill. O caminho exato pode mudar com versões do app.

**No Claude Code (recebe atualizações):**
```
/plugin marketplace add samuelobner/bnr-edicao
/plugin install bnr-edicao@bnr-edicao
```
(O repositório é privado: você precisa ter sido convidado no GitHub.) Para atualizar: `/plugin marketplace update bnr-edicao`.

## Primeiro uso (uma vez, ~15 minutos)
1. Crie uma pasta sua, por exemplo `BNR Estudio`, **fora** da pasta da skill e fora de pastas sincronizadas com nuvem pesada.
2. No app Claude, conecte essa pasta e a pasta dos seus projetos.
3. Peça: **"Vamos configurar a BNR Edição. Cria o meu estúdio."**
4. Responda as perguntas (uma por vez). No fim, o Claude salva o seu `estudio.md`: suas pastas, biblioteca de efeitos, assinatura, formatos e gosto.
5. Faça um teste com um vídeo curto que você já editou à mão e compare.

## No dia a dia
Abra o DaVinci com o projeto, abra o Claude e peça do jeito que você fala. Exemplos:

- "**Decupa** as entrevistas da pasta BRUTOS: só os acertos na V2, cor laranja pro dia 1."
- "**Analisa os takes** dessa timeline e marca os ruins."
- "**Corta** essa fala tirando as pausas e os erros. Me mostra a ficha antes."
- "**Faz a legenda premium** desse reels nas cores da <marca>. Me mostra 10 segundos primeiro."
- "**Edita esse depoimento** na íntegra, padrão depoimento."
- "**Monta o mapa de motion** do gancho desse vídeo do YouTube."
- "**Prepara a decupagem do aftermovie**: organiza por dia e me dá os 30 melhores momentos."
- "**Marca as batidas** dessa música na timeline."
- "**Entrega** o v1 do <cliente> no Kroma com esse link do Drive."
- "**Lê os ajustes** que o cliente pediu no Kroma e monta a lista comigo."
- "**Aplica os aprendizados** desse projeto."

O Claude trabalha uma etapa por vez, mostra o plano, espera o seu ok e avisa antes de mexer na timeline.

## Dicas que fazem diferença
- **Grave pensando na edição:** diga "valendo" antes do take bom e deixe 3 segundos de silêncio entre tentativas. Isso corta muito o trabalho de achar takes.
- **Perfil de cada cliente:** logo, cores, fontes e o que ele aprovou. Cada cliente com a sua identidade, sem misturar.
- **Referências de estilo são opcionais.** A skill já vem com um estilo premium aprovado. Se quiser que tudo saia no seu estilo, peça "vamos montar o meu perfil de estilo" e separe 3 a 5 trechos de vídeos que você admira (30 minutos).
- **Anote os aprendizados.** Quando corrigir o Claude, diga "anota isso como aprendizado". No fim do projeto, ele propõe o que vai para o seu estúdio e o que vale mandar para a skill de todos.
- **Limpe o chat entre etapas** em projetos grandes: tudo fica salvo na ficha do projeto.

## Mandar melhorias
Achou algo que melhora a skill para todos? Peça ao Claude: "**prepara essa melhoria para mandar para a skill**". Mande o texto para o Samuel, ou abra uma *issue* no repositório. O autor revisa, e quem contribuiu ganha crédito no histórico de versões.

## Autoria e licença
Criada por **Samuel Óbner — BNR Films**. Licença CC BY-NC-SA 4.0 com permissão para uso em trabalhos pagos de edição (ver `LICENSE.md`). Você pode adaptar para o seu jeito (o seu jeito fica no seu `estudio.md`), mas não pode remover o crédito, renomear como sua ou vender a skill.

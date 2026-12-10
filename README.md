# BNR Edição

Skills de edição de vídeo da **BNR Films** para o Claude, criadas por **Samuel Óbner**.

## BNR Edição de Conteúdos
Método completo para editar **conteúdos curtos e longos** no DaVinci Resolve com o Claude: reels, pílulas, depoimentos, comerciais, vídeos de YouTube e curso, e a **decupagem assistida de aftermovie**. Vai da análise do material à entrega ao cliente pelo **Kroma** (Drive, Sala de Revisão, ajustes).

- Decupagem e análise de takes (o que é erro, o que não é, movimento de câmera, continuidade, transcrição)
- Corte de fala com precisão de quadro e conferência palavra por palavra
- Legendas animadas premium nas cores de cada cliente, com motor de render próprio
- Motion, câmera e som em camadas
- Entrega e ajustes do cliente no Kroma
- Estúdio do editor, perfil do cliente e caderno de aprendizados

👉 **Comece por [COMO-USAR.md](COMO-USAR.md).**

## Instalar
**Claude Code** (recebe atualizações):
```
/plugin marketplace add samuelobner/bnr-edicao
/plugin install bnr-edicao@bnr-edicao
```
Atualizar: `/plugin marketplace update bnr-edicao`.

**App Claude:** baixe [`dist/bnr-edicao-conteudos.skill`](dist/bnr-edicao-conteudos.skill) (botão de download na página do arquivo) e envie nas configurações de skills do app.

## Estrutura
```
.claude-plugin/marketplace.json        catálogo (para o Claude Code)
plugins/bnr-edicao/
  .claude-plugin/plugin.json
  skills/bnr-edicao-conteudos/
    SKILL.md                           roteador e regras
    COMO-USAR.md                       tutorial
    referencias/00 … 13                o método, etapa por etapa
    modelos/                           estúdio, ficha de edição, aprendizados
    scripts/                           motor de legendas e motion
    exemplos/                          configurações de exemplo e paleta
```

## Contribuir
Melhorias entram pelo autor: abra uma *issue* ou mande a sugestão ao Samuel (ver `referencias/13-aprendizados.md`). Contribuições aceitas ganham crédito no [CHANGELOG.md](CHANGELOG.md).

## Licença
© 2026 Samuel Óbner — BNR Films. **CC BY-NC-SA 4.0**, com permissão para uso como ferramenta em trabalhos pagos de edição. Não é permitido remover o crédito, renomear como obra própria nem vender a skill. Ver [LICENSE.md](LICENSE.md) e [NOTICE.md](NOTICE.md).

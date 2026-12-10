# 12 · Estilo, referências e perfil do cliente (opcional)

**Não é obrigatório.** A skill já vem com um estilo de partida medido e aprovado em projetos reais da BNR (legendas premium, ritmo de conteúdo, depoimento calmo, ofício de motion). Um editor pode usar só isso e ajustar pelo caminho. Esta etapa serve para quem quer que o Claude edite **no estilo dele** ou de um cliente específico.

## Quando vale a pena
- O editor tem uma assinatura visual forte e quer que tudo saia nela.
- Um cliente tem identidade própria (marca, tom) que precisa ser respeitada em todos os vídeos.
- Os primeiros vídeos com a skill saíram "genéricos" demais para o gosto dele.

## Versão rápida (30 minutos, recomendada)
1. O editor junta **3 a 5 trechos curtos** (5–30 s) de vídeos de que gosta, com uma linha para cada um: o que chamou a atenção ("o jeito que o texto entra", "a câmera que nunca para").
2. O Claude olha cada trecho em folhas de contato (quadros a cada poucos quadros, com o tempo) e descreve: velocidade das entradas, tipo de troca, posição e tamanho do texto, quanto zoom, densidade de animação, uso de som.
3. Mostra ao editor 3 a 5 frases do tipo "seus vídeos preferidos fazem X" e ele confirma, corrige ou acrescenta.
4. O resultado vai para o `estudio.md` (gosto do editor) ou para `clientes/<cliente>/perfil.md` (identidade do cliente). **Com origem:** "entradas em ~15 quadros, ref 02 e 04". Regra sem origem vira chute.

## Versão completa (para quem quer medir)
Detector de cenas para separar tomadas, fluxo óptico para medir zoom e deslocamento da câmera quadro a quadro, comparação da curva medida com curvas conhecidas (ease-out, ease-in etc.). Os scripts são escritos na primeira análise e guardados na pasta do estúdio para as próximas.

## O perfil do cliente (`clientes/<cliente>/perfil.md`)
- Logo (PNG transparente/SVG), cores (com códigos), fontes (com arquivos), `paleta.json` para o motor.
- Tom (sério, leve, técnico), público, o que o cliente já aprovou e o que reprovou.
- O que pode e o que não pode (ex.: "não mostrar resultado de procedimento", "nome dos alunos só com autorização").
- Referências dele, se mandou.

## Regras
- Referência é para medir **o jeito de mover**, nunca para copiar o desenho, a marca ou o texto de outra pessoa.
- O visual (cores, fontes, material, logo) vem do editor e do cliente, não das referências.
- Catálogo de padrões que já funcionaram é repertório, não obrigação: no gancho, um conceito próprio do assunto vale mais.
- Perfil novo para cada cliente com identidade própria; nunca misturar.

## Repertório de partida (catálogo BNR, por família)
- **Minimal premium:** pouco elemento, muito respiro, serifada elegante, entradas suaves.
- **Kinetic bold:** palavras grandes, cortes rápidos, punch, impacto.
- **Clínica/serviço premium:** cartões de vidro claro, tons quentes ou da marca, calmo, confiável. Bom para saúde, estética, educação (com minimal premium, nas cores da marca).
- **Editorial escuro:** fundo escuro, tipografia de revista, contraste forte.
- **Colagem maximalista:** recortes, texturas, várias camadas (usar com moderação).
- **Walk and talk:** pessoa andando e falando, câmera acompanhando, texto preso ao movimento.
Comum aos que funcionam: gancho em 2 níveis, texto atrás da pessoa, entradas de 3–5 quadros com desfoque e overshoot, punch-in na ênfase, efeito sonoro em toda entrada.

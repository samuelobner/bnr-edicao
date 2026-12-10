# Motor de legendas e motion (scripts)

Parte da skill BNR Edição de Conteúdos (Samuel Óbner / BNR Films). Guia completo: `../referencias/08-legendas-e-motor.md`.

## Preparar
- Python 3 com `pillow` e `numpy`; `ffmpeg` no sistema. Para texto atrás da pessoa: `rembg` e `onnxruntime`.
  `pip install pillow numpy rembg onnxruntime` (na nuvem do Claude, acrescente `--break-system-packages`).
- Pasta de trabalho do vídeo com: `base.mp4` (ou o nome do `cfg`), `paleta.json` (cores e fontes do cliente; modelo em `../exemplos/paleta_exemplo.json`), `fonts/`, `logo.png`, `sfx/` (efeitos e `music.mp3`), `cfg_<nome>.py` ou `ov_<nome>.py`.
- Rode **de dentro da pasta de trabalho** (ou defina `BNR_WORK=<pasta>`). Os scripts acham os `cfg_` e `ov_` nessa pasta.

## Comandos
| Comando | O que faz |
|---|---|
| `python3 <skill>/scripts/run.py <nome> matte` | recorta a pessoa nos quadros com texto atrás |
| `python3 <skill>/scripts/preview.py <nome> 20,95,160` | folha com quadros-chave (`pv_<nome>.jpg`) para conferir antes do render |
| `python3 <skill>/scripts/run.py <nome> all` | render completo: vídeo + áudio + mux em `out/` |
| `python3 <skill>/scripts/overlay.py <nome>` | modo DaVinci: uma sequência PNG com alfa por linha de legenda (`overlays_<nome>/` + zip) |
| `python3 <skill>/scripts/pack.py <arquivo> <TAG> [saida]` | divide arquivo grande em partes de 23 MB para transferir; imprime o MD5 |

## Cuidados
- Em 4K, no máximo 2 renders ao mesmo tempo (memória).
- A paleta padrão do motor é só exemplo de formato. Cada cliente usa a dele.

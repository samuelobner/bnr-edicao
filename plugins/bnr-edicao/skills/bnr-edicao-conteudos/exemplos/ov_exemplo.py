# Legendas para montar DENTRO do DaVinci (modo B): cada linha vira uma sequência PNG com alfa.
# Uso (na pasta de trabalho, com paleta.json e fonts/):  python3 <skill>/scripts/overlay.py exemplo
# Campos: (nome_da_linha, tipo, texto, cor, x, y, quadro_entrada, quadro_saida, grupo, tamanho)
#   tipo: 'S' linha pequena | 'K' palavra-chave serifada | 'N' número/revelação em caixa alta
#   cor: 'light' (texto claro, para cena escura) | 'dark' (texto escuro, para cena clara)
#   x, y em base 1080x1920 (o motor multiplica para 4K). Quadros contados a partir do início do trecho.
#   grupo: linhas do mesmo bloco; a mais antiga escurece para 42% quando a nova entra.
TAMANHO = (2160, 3840)   # 4K vertical; use (1080, 1920) se a timeline for Full HD
L, D = 'light', 'dark'
ITEMS = [
 ('01_gancho_linha', 'S', 'O erro que mais',    L, 540, 1250, 10, 70,  'A', None),
 ('02_gancho_chave', 'K', 'atrasa entrega',     L, 540, 1365, 22, 70,  'A', 170),
 ('03_numero',       'N', '3 DIAS',             L, 540, 1380, 75, 120, None, 190),
]

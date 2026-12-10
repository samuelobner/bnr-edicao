"""Divide um arquivo grande em partes de 23 MB (cabeçalho BNRPART0) para enviar ao PC por ferramentas com limite de 25 MB.
Uso: python3 pack.py <arquivo> <TAG> [pasta_saida]   (padrão: /mnt/user-data/outputs/p). Imprime MD5, tamanho e nº de partes."""
import sys,os,hashlib
src,tag=sys.argv[1],sys.argv[2]
out_dir=sys.argv[3] if len(sys.argv)>3 else '/mnt/user-data/outputs/p'
os.makedirs(out_dir,exist_ok=True)
data=open(src,'rb').read(); n=23*1024*1024; out=[]
for i in range(0,len(data),n):
    p=os.path.join(out_dir,'%s_%02d.bin'%(tag,i//n))
    open(p,'wb').write(b'BNRPART0'+data[i:i+n]); out.append(p)
print(hashlib.md5(data).hexdigest(), len(data), len(out))

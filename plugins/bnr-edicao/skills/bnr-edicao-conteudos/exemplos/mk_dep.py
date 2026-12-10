# Gera cfg_D1.py e cfg_D2.py para DEPOIMENTOS (acabamento premium calmo, cartão de identificação, legenda de 1 linha).
# Os blocos D1/D2 são [quadro_inicio, quadro_fim, "texto"] tirados da transcrição; KW = frases que vão em serifada.
# Textos e nomes fictícios: nome de pessoa real só se o cliente confirmou; nunca inventar.
TOPO = 'DEPOIMENTO · NOME DO CURSO OU EVENTO'
SUB = 'Aluna de <quem ensina>'
D1=[[9,26,"Bom, meu nome é"],[26,63,"Ana, hoje eu estou"],[63,92,"aqui fazendo o"],[92,137,"curso de edição,"],[159,191,"é o meu segundo curso"],[191,231,"com essa escola, então está"],[231,245,"contribuindo"],[245,272,"muito com o meu"],[275,286,"crescimento"],[286,330,"profissional."]]
D2=[[2653,2710,"O curso de edição"],[2710,2784,"foi muito bom, principalmente"],[2784,2860,"a parte prática,"],[2892,2975,"e ele vai me dar várias"],[2975,3013,"outras possibilidades."]]
KW1={"curso de edição,","profissional."}
KW2={"a parte prática,","outras possibilidades."}
def build(ch, off, kw, color, name, outname, nfoot, cam_pivot, music_off, ycap, ycard):
    ch=[[a-off,b-off,t] for a,b,t in ch]
    els=[]
    for i,(a,b,t) in enumerate(ch):
        nxt=ch[i+1][0] if i+1<len(ch) else b+10
        out=nxt-1 if nxt-b<=14 else b+6
        key=t in kw
        if key: els.append(dict(t='K',txt=t,size=130,color=color,x=540,y=ycap+10,**{'in':a,'out':out}))
        else: els.append(dict(t='S',txt=t,color=color,x=540,y=ycap,**{'in':a,'out':out}))
    els.append(dict(t='CARD',top=TOPO,name=name,sub=SUB,x=540,y=ycard,**{'in':14,'out':150}))
    last=ch[-1][1]; sig=last+4; total=sig+74
    cam=[]; segs=[0]+[a for a,b,t in ch if t[0].isupper() and a>0]+[nfoot]
    s=1.0
    for i in range(len(segs)-1):
        a,b=segs[i],segs[i+1]; t=1.0+0.045
        cam.append((a,min(a+10,b),s,1.0,'io') if s!=1.0 else (a,a,1,1,'io'))
        cam.append((min(a+10,b),b,1.0,t,'io')); s=t
    cam.append((nfoot,9999,s,s,'io'))
    return dict(W=1080,H=1920,base=None,nfoot=nfoot,sig=sig,total=total,pivot=cam_pivot,music_off=music_off,music_db=-27,
        outname=outname,elements=els,cam=cam,impacts=[],flashes=[],shake=0.35,grain=3.0,vig=0.16,
        sfx=[(14,'pop-sound-effect-226108.mp3',-26),(sig-2,'ambient-pad-logo-185795.mp3',-15)])
import json
c1=build(D1,0,KW1,'dark','Ana','Depoimento 1 - Ana v2.mp4',380,(0.5,0.22),150,1460,1235); c1['base']='D1.mp4'
c2=build(D2,2653,KW2,'light',None,'Depoimento 2 v2.mp4',380,(0.5,0.22),200,1300,1120); c2['base']='D2.mp4'
open('cfg_D1.py','w').write('CFG='+repr(c1)); open('cfg_D2.py','w').write('CFG='+repr(c2))
print(c1['sig'],c1['total'],c2['sig'],c2['total'])

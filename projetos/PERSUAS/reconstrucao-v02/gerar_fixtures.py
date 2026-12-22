from pathlib import Path
import json
from PIL import Image,ImageDraw
from persuas import ROOT
p=ROOT/'fixtures'
lotes=[]
for i in range(8):
    rows=[]
    for j,met in enumerate(('referencias_validas','cabecalhos_consistentes')):
        for v in ('A','B'):
            n=22+i%3
            k=(17 if j==0 else 8)+(v=='B')*2+(i%3)-int(i==7 and j==0)
            rows.append(dict(metrica=met,variante=v,verificados=n,conformes=k))
    lotes.append(dict(schema='qualidade_editorial/1',lote=f'fixture-{i+1:02}',fonte='sintetico',
                      particao='treino' if i<5 else 'reserva',medidas=rows))
(p/'lotes-sinteticos.json').write_text(json.dumps(lotes,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(p/'editorial-exemplo.txt').write_text('Guia da biblioteca municipal fictícia.\n\nCargas e embalagens são simuladas.\n',encoding='utf8')
im=Image.new('RGBA',(96,96));d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,92,92),radius=21,fill='#101a2c')
d.rounded_rectangle((25,24,65,54),radius=13,fill='#e4c4ff')
d.rectangle((25,25,36,73),fill='#e4c4ff')
d.rounded_rectangle((37,34,55,44),radius=4,fill='#101a2c')
d.line(((55,72),(64,80),(79,61)),fill='#64e5cb',width=7,joint='curve')
im.save(ROOT/'web'/'persuas.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(64,64)])

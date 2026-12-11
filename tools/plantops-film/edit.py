from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math, subprocess, json, os, sys
ROOT=Path(__file__).parent
OUT=ROOT/'render'; OUT.mkdir(exist_ok=True)
W,H=1920,1080
BG='#0D1C1C'; FG='#F1F6F2'; MUTED='#A3B8B4'; ACC='#75E0AD'; LINE='#29443F'
FONT='/usr/share/fonts/truetype/lato/Lato-'
def font(n,style='Regular'): return ImageFont.truetype(FONT+style+'.ttf',n)
def text(d,xy,s,n=30,fill=FG,style='Regular',anchor=None): d.text(xy,s,font=font(n,style),fill=fill,anchor=anchor)
def base():
 im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
 for x in range(0,W,80): d.line((x,0,x,H),fill='#142524')
 for y in range(0,H,80): d.line((0,y,W,y),fill='#142524')
 d.rectangle((0,0,W,8),fill=ACC); return im,d
def brand(d,x=76,y=55):
 d.rounded_rectangle((x,y,x+44,y+44),radius=10,fill=ACC)
 d.line((x+10,y+30,x+21,y+12,x+33,y+30),fill=BG,width=5,joint='curve');d.line((x+15,y+25,x+28,y+25),fill=BG,width=3)
 text(d,(x+58,y+22),'PlantOps',31,FG,'Bold',anchor='lm')
def save(im,name): im.save(OUT/(name+'.png'))
im,d=base(); brand(d);text(d,(77,195),'DEMO DE PRODUCTO  /  01',25,ACC,'Bold');text(d,(73,270),'Mantenimiento',86,FG,'Heavy');text(d,(73,365),'industrial.',86,FG,'Heavy');text(d,(77,491),'Activos, incidencias y órdenes',37,MUTED);text(d,(77,540),'en un mismo flujo de trabajo.',37,MUTED);d.line((77,670,780,670),fill=LINE,width=2);text(d,(77,712),'ANDRÉS VALENCIA',28,FG,'Bold');text(d,(77,756),'React · NestJS · PostgreSQL',27,MUTED);text(d,(77,1000),'Demostración con datos ficticios · Sin conexión a sistemas reales',24,ACC)
s=Image.open(ROOT/'stills/demo-dashboard-desktop.png').convert('RGB'); s.thumbnail((994,700),Image.Resampling.LANCZOS); x,y=872,230; d.rounded_rectangle((x-13,y-48,x+s.width+13,y+s.height+13),radius=16,fill='#203331',outline='#45635B',width=2);d.ellipse((x+8,y-31,x+19,y-20),fill=ACC);text(d,(x+34,y-25),'Vista general · PlantOps',18,MUTED,anchor='lm');im.paste(s,(x,y));save(im,'intro')
for name,num,title,sub in [('01-dashboard','01','Una vista clara de las operaciones','Indicadores, incidencias recientes y modo oscuro.'),('02-assets-orders','02','Del activo a la orden de trabajo','Consulta las incidencias vinculadas y el historial de intervención.'),('03-incident-report','03','Registra una incidencia en segundos','Selecciona el activo, describe el problema y registra el aviso.')]:
 im,d=base();brand(d,78,25);text(d,(1840,45),num+' / 03',25,ACC,'Bold',anchor='rm');text(d,(960,45),title,35,FG,'Bold',anchor='mm');d.rounded_rectangle((151,90,1769,1008),radius=14,fill='#263C37',outline='#49665E',width=2);text(d,(960,1044),sub,26,FG,'Regular',anchor='mm');save(im,name)
im,d=base();brand(d);text(d,(80,185),'INGENIERÍA VERIFICABLE',27,ACC,'Bold');text(d,(80,241),'No solo una interfaz.',74,FG,'Heavy');text(d,(80,341),'Pruebas reproducibles detrás del producto.',35,MUTED)
for i,(n,head,desc) in enumerate([('13/13','Demo compilada','Pruebas reales de navegador'),('26/26','Integración aislada','NestJS + PostgreSQL desechable')]):
 x=80+i*890;d.rounded_rectangle((x,470,x+850,815),radius=20,fill='#152E2A',outline='#35564D',width=2);text(d,(x+40,504),n,113,ACC,'Heavy');text(d,(x+40,657),head,39,FG,'Bold');text(d,(x+40,716),desc,27,MUTED)
text(d,(80,1000),'Pruebas de la revisión ba787f1 · GitHub Actions · 11/12/2026',24,MUTED);save(im,'evidence')
im,d=base();brand(d);text(d,(960,244),'Explora PlantOps.',95,FG,'Heavy',anchor='mm');text(d,(960,352),'Prueba la demo. Revisa el código.',42,MUTED,anchor='mm');d.rounded_rectangle((360,465,1560,593),radius=16,fill=ACC);text(d,(960,529),'razonko.com/demos/plantops/',51,BG,'Bold',anchor='mm');text(d,(960,692),'github.com/andresvalencia72/plantops',34,FG,anchor='mm');text(d,(960,811),'ANDRÉS VALENCIA  /  FULL STACK DEVELOPER',28,MUTED,'Bold',anchor='mm');text(d,(960,1000),'Demo estática · Datos ficticios · Producto autenticado no desplegado',25,MUTED,anchor='mm');save(im,'outro')
def ff(args): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y']+args,check=True)
def duration(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(p)]))
enc=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','-threads','4']
segments=[]
def card(name,seconds):
 dest=OUT/(name+'.mp4');ff(['-loop','1','-framerate','30','-i',str(OUT/(name+'.png')),'-t',str(seconds),'-vf',f'fade=t=in:st=0:d=0.25,fade=t=out:st={seconds-.22}:d=0.22',*enc,'-an',str(dest)]);segments.append(dest)
def clip(name,src,trim):
 d=duration(src)-trim;dest=OUT/(name+'.mp4');ff(['-loop','1','-framerate','30','-i',str(OUT/(name+'.png')),'-ss',str(trim),'-i',str(src),'-filter_complex',f'[1:v]scale=1600:900,fps=30,setsar=1[v];[0:v][v]overlay=160:99:shortest=1,fade=t=in:st=0:d=0.18,fade=t=out:st={max(.1,d-.18)}:d=0.18[out]','-map','[out]','-t',str(d),*enc,'-an',str(dest)]);segments.append(dest)
if __name__=='__main__':
 if len(sys.argv)<2: print('Cards ready. Pass directory with real WebM recordings.');sys.exit(0)
 raw=Path(sys.argv[1]);card('intro',4)
 for name in ['01-dashboard','02-assets-orders','03-incident-report']:
  clip(name,raw/(name+'.webm'),1.0)
 card('evidence',5);card('outro',4.5)
 lst=OUT/'concat.txt';lst.write_text(''.join(f"file '{p.name}'\n" for p in segments));result=ROOT.parent/'PlantOps_Demo_Profesional_CHQ_S03.mp4';ff(['-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(result)]);print(result,duration(result))

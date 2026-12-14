"""Regenera los recursos del perfil. Requiere Pillow y fuentes Segoe UI/Consolas en Windows."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from html import escape

OUT=Path(__file__).resolve().parents[1]/"assets"
OUT.mkdir(exist_ok=True)
FONT=Path("C:/Windows/Fonts")
BG="#0b111a"; PANEL="#101b28"; INK="#e7eef9"; MUTED="#a2b3c9"; TEAL="#60e6cb"; BLUE="#7aa7ff"; LINE="#26384a"
def font(size,bold=False,mono=False):
    return ImageFont.truetype(str(FONT/("consola.ttf" if mono else "segoeuib.ttf" if bold else "segoeui.ttf")),size)
def text(d,xy,s,size=18,color=INK,bold=False,mono=False):
    d.text(xy,s,font=font(size,bold,mono),fill=color)
def canvas(w,h):
    im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=18,outline=LINE,width=2)
    return im,d
def dot(d,x,y,r,color):
    d.ellipse((x-r,y-r,x+r,y+r),fill=color)
def savegif(name,frames,duration=85):
    # Shared palette avoids color flicker between frames.
    pal=frames[0].quantize(colors=192,method=Image.Quantize.MEDIANCUT)
    frames=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
    frames[0].save(OUT/name,save_all=True,append_images=frames[1:],duration=duration,loop=0,optimize=True,disposal=1)
    print(name,len(frames),(OUT/name).stat().st_size)
def banner():
    w,h=1100,322
    frames=[]
    for i in range(48):
        t=i/48; im,d=canvas(w,h)
        # Subtle technical grid, confined to the graphic.
        for x in range(730,1080,26):
            d.line((x,17,x,h-18),fill="#14212f")
        for y in range(18,h-18,26):
            d.line((730,y,1080,y),fill="#14212f")
        d.line((32,28,112,28),fill=TEAL,width=3)
        text(d,(126,18),"PORTFOLIO TÉCNICO  /  MADRID, ES",14,TEAL,mono=True)
        text(d,(32,58),"Javier Ordóñez",48,INK,True)
        text(d,(32,112),"Muñoz",48,INK,True)
        text(d,(34,180),"Sistemas · Ciberseguridad · Cloud",25,BLUE,True)
        text(d,(34,220),"ASIR + especialización en ciberseguridad",19,MUTED)
        d.rounded_rectangle((32,264,697,297),radius=9,fill="#142c2d",outline="#23534d")
        dot(d,50,280,5,TEAL)
        text(d,(65,269),"PERFIL JUNIOR  /  PRÁCTICAS Y PRIMER EMPLEO",15,TEAL,mono=True)
        cx,cy=915,160
        for radius in (55,87,119):
            d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline="#284356",width=1)
        nodes=[]
        for j in range(6):
            a=2*math.pi*j/6-math.pi/2
            nodes.append((cx+119*math.cos(a),cy+119*math.sin(a)))
        for j,(x,y) in enumerate(nodes):
            nx,ny=nodes[(j+1)%6]
            d.line((x,y,nx,ny),fill="#304c5d",width=2)
            d.line((cx,cy,x,y),fill="#233c4b",width=1)
            dot(d,x,y,5,BLUE if j%2 else TEAL)
        for j in range(3):
            a=2*math.pi*(t+j/3)
            x,y=cx+87*math.cos(a),cy+87*math.sin(a)
            dot(d,x,y,8,"#204e57"); dot(d,x,y,4,TEAL)
        # A small central shield and check; abstract diagram, not a status signal.
        shield=[(cx,cy-35),(cx+31,cy-22),(cx+26,cy+12),(cx,cy+35),(cx-26,cy+12),(cx-31,cy-22)]
        d.polygon(shield,fill="#142a37"); d.line(shield+[shield[0]],fill=TEAL,width=3,joint="curve")
        d.line((cx-13,cy,cx-3,cy+10,cx+15,cy-10),fill=TEAL,width=4,joint="curve")
        text(d,(791,294),"IDENTIDAD / INFRAESTRUCTURA",13,MUTED,mono=True)
        frames.append(im)
    savegif("cabecera.gif",frames)
def flow():
    w,h=1100,132
    frames=[]
    labels=[("01","CONFIGURO","Sistemas y redes"),("02","VERIFICO","Pruebas y auditoría"),("03","DOCUMENTO","Evidencias reproducibles")]
    for i in range(36):
        im,d=canvas(w,h)
        text(d,(24,12),"MI FORMA DE TRABAJAR",13,TEAL,mono=True)
        for j,(num,title,sub) in enumerate(labels):
            x=24+j*357
            d.rounded_rectangle((x,39,x+337,110),radius=10,fill=PANEL,outline=LINE)
            text(d,(x+13,49),num,15,TEAL,mono=True)
            text(d,(x+55,47),title,21,INK,True)
            text(d,(x+55,76),sub,16,MUTED)
        for j in range(2):
            x=361+357*j
            d.line((x,75,x+20,75),fill=LINE,width=2)
            dot(d,x+int((i/36*20+j*7)%20),75,3,TEAL)
        frames.append(im)
    savegif("flujo.gif",frames,95)
def card(name,tag,title,desc,metric,detail,accent,footer):
    esc=escape
    # Keep every line deliberately short for the 520px card.
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="540" height="220" viewBox="0 0 540 220" role="img" aria-labelledby="title description">
<title id="title">{esc(title)}</title><desc id="description">{esc(desc+" "+metric+" "+detail+" "+footer)}</desc>
<rect x="1" y="1" width="538" height="218" rx="15" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
<path d="M22 18H86" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
<text x="22" y="42" font-family="Consolas,monospace" font-size="13" fill="{accent}" letter-spacing="1">{esc(tag)}</text>
<text x="22" y="76" font-family="Segoe UI,Arial,sans-serif" font-size="27" font-weight="700" fill="{INK}">{esc(title)}</text>
<text x="22" y="104" font-family="Segoe UI,Arial,sans-serif" font-size="17" fill="{MUTED}">{esc(desc)}</text>
<rect x="22" y="122" width="496" height="52" rx="8" fill="{PANEL}" stroke="{LINE}"/>
<text x="35" y="155" font-family="Segoe UI,Arial,sans-serif" font-size="24" font-weight="700" fill="{accent}">{esc(metric)}</text>
<text x="190" y="153" font-family="Segoe UI,Arial,sans-serif" font-size="16" fill="{INK}">{esc(detail)}</text>
<text x="22" y="202" font-family="Consolas,monospace" font-size="13" fill="{MUTED}">{esc(footer)}</text>
</svg>'''
    (OUT/name).write_text(svg,encoding="utf-8")
if __name__=="__main__":
    banner(); flow()
    card("ssh-guard.svg","01 / DEFENSA Y AUTOMATIZACIÓN","SSH Guard","Monitorización de accesos SSH en Linux","12/12","Pruebas automatizadas",TEAL,"PYTHON · LINUX · SYSLOG · WEBHOOK")
    card("aws-iam.svg","02 / CLOUD SECURITY","TechSolutions · AWS IAM","Gobierno IAM y remediación en LocalStack","11 → 0","Incumplimientos de configuración",BLUE,"19 PRUEBAS · CI VERIFICADA · PRIVADO")
    card("technova.svg","03 / INFRAESTRUCTURA","TechNova Solutions","Laboratorio de infraestructura corporativa","7 módulos","Proyecto intermodular de ASIR",TEAL,"WINDOWS SERVER · CISCO · POSTGRESQL")
    card("especializacion.svg","04 / FORMACIÓN TÉCNICA","Ciberseguridad","Ejercicios y proyectos de especialización","5 áreas","Programación, web y datos",BLUE,"PYTHON · SQL · JAVASCRIPT · NOSQL")

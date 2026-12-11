"""Gera os diagramas C4 e o fluxo dinâmico do SkySpell em SVG.

Uso: python3 tools/diagramas.py
Saída: docs/arquitetura/img/*.svg
Opcional: com o pacote cairosvg instalado, também gera uma prévia em PNG em /tmp/skyspell-diagramas/.

Para mudar um diagrama, edite as caixas (box/step) e setas (arrow) da seção dele
e rode o script de novo. A notação segue o modelo C4 (https://c4model.com/), com as cores
da identidade do SkySpell (design/identidade-visual.md) e a legenda dentro de cada diagrama.
"""
import html, os
try:
    import cairosvg
except ImportError:
    cairosvg = None
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, 'docs', 'arquitetura', 'img')
PREVIA = '/tmp/skyspell-diagramas'
# Cores da identidade do SkySpell (Let's Code Design System). Para outro projeto, troque só este bloco.
FG='#0D0D0D'; LINE='#8A8A8A'; MUTED='#5E5E5E'; LANE0='#F5F5F5'; LANE1='#FFFFFF'; CARD='#ffffff'
RECORD='#F5F5F5'; RECORD_TXT='#0D0D0D'
PERSON='#5E5E5E'; SYSTEM='#DFFF00'; CONT='#FFFFFF'; EXT='#F5F5F5'
FONT="Inter,system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
e=html.escape
class S:
    """Um diagrama SVG: caixas C4, setas com rótulo, fronteira e raias."""
    def __init__(s,w,h,label,bg=CARD):
        s.w,s.h,s.label=w,h,label; s.halo=bg; s.o=[f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    def box(s,x,y,w,h,title,tag,lines,color,person=False,txt='#fff',dashed=False):
        cx=x+w/2; n0=len(s.o)  # o grupo .el deixa a página interativa destacar a caixa
        if person: s.o.append(f'<circle cx="{cx}" cy="{y-2}" r="16" fill="{color}"/>')
        if dashed:
            # hipótese: mesma cor, mais clara, com borda tracejada e texto escuro
            fill,bd={SYSTEM:('#F7FFBF','#A0B300')}.get(color,('#FFFFFF','#8A8A8A'))
            s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{bd}" stroke-width="2" stroke-dasharray="7 5"/>'); txt=FG
        else:
            if color in ('#DFFF00','#FFFFFF','#F5F5F5'):
                txt='#0D0D0D'
                bd={'#DFFF00':'#A0B300','#FFFFFF':'#8A8A8A','#F5F5F5':'#D6D6D6'}[color]
                sw='1.5'
                s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{color}" stroke="{bd}" stroke-width="{sw}"/>')
            else:
                s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{color}"/>')
        # centraliza o bloco (título, etiqueta e linhas) na altura da caixa
        bloco=50+(len(lines)-1)*15 if lines else 30
        ty=y+(h-bloco)/2+11
        s.o.append(f'<text x="{cx}" y="{ty}" text-anchor="middle" fill="{txt}" font-size="14" font-weight="700">{e(title)}</text>')
        s.o.append(f'<text x="{cx}" y="{ty+16}" text-anchor="middle" fill="{txt}" font-size="11" opacity=".85">[{e(tag)}]</text>')
        for i,l in enumerate(lines):
            s.o.append(f'<text x="{cx}" y="{ty+36+i*15}" text-anchor="middle" fill="{txt}" font-size="11.5">{e(l)}</text>')
        s.o[n0:]=['<g class="el">'+''.join(s.o[n0:])+'</g>']
    def arrow(s,pts,label=None,lx=None,ly=None,anchor='middle',dash=False,label2=None):
        n0=len(s.o); p=' '.join(f'{a},{b}' for a,b in pts)
        da=' stroke-dasharray="6 4"' if dash else ''
        s.o.append(f'<polyline points="{p}" fill="none" stroke="{LINE}" stroke-width="1.5"{da} marker-end="url(#ah)"/>')
        if label:
            s.lbl(lx,ly,label,anchor)
            if label2: s.lbl(lx,ly+14,label2,anchor)
        s.o[n0:]=['<g class="el">'+''.join(s.o[n0:])+'</g>']
    def lbl(s,x,y,t,anchor='middle'):
        s.o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="11.5" fill="{s.halo}" stroke="{s.halo}" stroke-width="5" stroke-linejoin="round">{e(t)}</text>')
        s.o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="11.5" fill="{FG}">{e(t)}</text>')
    def boundary(s,x,y,w,h,label):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{LINE}" stroke-width="1.4" stroke-dasharray="8 5"/>')
        s.o.append(f'<text x="{x+14}" y="{y+h-14}" fill="{FG}" font-size="13" font-weight="700">{e(label)}</text>')
    def raw(s,t): s.o.append(t)
    def svg(s):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-label="{e(s.label)}" font-family="{FONT}">'
                f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>'
                + ''.join(s.o) + '</svg>')
    def save(s,name):
        t=s.svg()
        os.makedirs(SAIDA, exist_ok=True)
        open(os.path.join(SAIDA, f'{name}.svg'),'w',encoding='utf-8').write(t)
        if cairosvg:
            os.makedirs(PREVIA, exist_ok=True)
            cairosvg.svg2png(bytestring=t.encode(),write_to=os.path.join(PREVIA, f'{name}.png'),output_width=int(s.w*1.4))

# ===== Nível 1 · Contexto (MVP) =====
d=S(1200,510,'Diagrama de contexto do MVP Mágico de Oz: o aluno faz as sessões pelo WhatsApp, o time SkySpell opera o MVP, e a Azure AI Speech gera os áudios.')
d.box(60,50,230,110,'Aluno','Pessoa',['Adulto brasileiro que quer','entender e escrever em inglês'],PERSON,person=True)
d.box(480,50,240,110,'WhatsApp','Sistema externo',['Canal das sessões: áudios,','respostas e fotos do ditado'],EXT)
d.box(910,50,230,110,'Time SkySpell','Pessoa',['Prepara as sessões, corrige','os ditados e mede os KRs'],PERSON,person=True)
d.box(450,290,300,140,'SkySpell · MVP Mágico de Oz','Sistema',['4 semanas, 3 sessões por semana:','ditado, porquê do erro e Termômetro,','operado à mão, sem app'],SYSTEM)
d.box(910,290,230,110,'Azure AI Speech','Sistema externo',['Gera os áudios das frases,','normal e devagar [validar]'],EXT)
d.arrow([(290,105),(480,105)],'ouve, escreve e',385,80,label2='responde ao Termômetro')
d.arrow([(600,290),(600,160)],'envia áudios, correções',608,215,'start',label2='e a próxima tarefa')
d.arrow([(960,160),(740,290)],'prepara, corrige',870,212,'start',label2='e registra os resultados')
d.arrow([(750,345),(910,345)],'gera os áudios',830,336)
d.arrow([(450,400),(250,400),(250,160)],'mostra a evolução',350,378,label2='(Dia 1 × Dia 30)')
def legend(dd,x,y):
    items=[('#5E5E5E','#5E5E5E','Pessoa'),('#DFFF00','#A0B300','Sistema em foco'),('#FFFFFF','#8A8A8A','Container'),('#F5F5F5','#D6D6D6','Sistema externo')]
    for i,(f,b,l) in enumerate(items):
        xx=x+i*170
        dd.raw(f'<rect x="{xx}" y="{y}" width="16" height="16" rx="4" fill="{f}" stroke="{b}" stroke-width="1.5"/><text x="{xx+24}" y="{y+13}" font-size="12.5" fill="#5E5E5E">{l}</text>')
legend(d,60,470)
d.save('n1-contexto-mvp')

# ===== Nível 2 · Containers (MVP) =====
d=S(1220,740,'Diagrama de containers do MVP: roteiro das sessões, biblioteca de áudios, planilha do MVP e regras de diagnóstico, ligados ao aluno, ao time, ao WhatsApp e à Azure AI Speech.')
d.boundary(260,150,720,520,'SkySpell · MVP Mágico de Oz [Sistema]')
d.box(510,30,200,84,'Time SkySpell','Pessoa',['opera o MVP à mão'],PERSON,person=True)
d.arrow([(610,114),(610,150)])
d.box(40,190,180,110,'Aluno','Pessoa',['adulto brasileiro'],PERSON,person=True)
d.box(40,400,180,110,'WhatsApp','Sistema externo',['canal das sessões'],EXT)
d.box(1020,190,180,110,'Azure AI Speech','Sistema externo',['Audio Content','Creation [validar]'],EXT)
d.box(290,190,300,110,'Roteiro das sessões','Container: documento',['Frases autorais das 4 semanas','e a ordem de cada sessão'],CONT)
d.box(650,190,300,110,'Biblioteca de áudios','Container: arquivos',['Cada frase em velocidade','normal e devagar'],CONT)
d.box(290,500,300,110,'Planilha do MVP','Container: planilha',['Uma linha por palavra: erro,','Termômetro, D+1 a D+30, KRs'],CONT)
d.box(650,500,300,110,'Regras de diagnóstico','Container: documento',['Ouvido, Português, Juntou,','Outro e regras do Termômetro'],CONT)
d.arrow([(110,300),(110,400)],'faz a sessão',104,356,'end')
d.arrow([(160,400),(160,300)],'recebe áudio',168,340,'start',label2='e correção')
d.arrow([(440,190),(440,170),(1110,170),(1110,190)],'texto das frases',1040,164)
d.arrow([(1020,245),(950,245)],'exporta',985,264,label2='MP3')
d.arrow([(800,300),(800,430),(220,430)],'áudio da sessão',700,422)
d.arrow([(220,480),(250,480),(250,535),(290,535)],'respostas',236,560,'end',label2='do aluno')
d.arrow([(650,555),(590,555)],'tipo do erro',620,541)
d.arrow([(440,500),(440,300)],'Caderno de Erros:',448,470,'start',label2='próximo check-in')
legend(d,40,705)
d.save('n2-containers-mvp')

# ===== Fluxo dinâmico em raias =====
W=1040; H=1440
d=S(W,H,'Fluxo dinâmico do MVP em raias: do convite à decisão da semana 5, com o loop das sessões e três decisões.')
lanes=[(0,240,'Aluno',LANE0),(240,340,'Time SkySpell',LANE1),(580,230,'WhatsApp e Azure',LANE0),(810,230,'Planilha do MVP',LANE1)]
for x,w,n,c in lanes:
    d.raw(f'<rect x="{x}" y="0" width="{w}" height="{H}" fill="{c}"/><text x="{x+w/2}" y="26" text-anchor="middle" fill="{FG}" font-size="14" font-weight="700">{e(n)}</text><line x1="{x}" y1="40" x2="{x+w}" y2="40" stroke="{FG}" opacity=".35"/>')
def step(x,y,w,t,sub,color=CONT,txt='#fff'):
    n0=len(d.o)
    if color in ('#FFFFFF','#F5F5F5','#DFFF00'): txt='#0D0D0D'
    bd='#8A8A8A' if color=='#FFFFFF' else ('#D6D6D6' if color=='#F5F5F5' else color)
    d.raw(f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="12" fill="{color}" stroke="{bd}" stroke-width="1.5"/>')
    if sub:
        d.raw(f'<text x="{x+w/2}" y="{y+25}" text-anchor="middle" fill="{txt}" font-size="13" font-weight="700">{e(t)}</text><text x="{x+w/2}" y="{y+42}" text-anchor="middle" fill="{txt}" font-size="11">{e(sub)}</text>')
    else:
        d.raw(f'<text x="{x+w/2}" y="{y+34}" text-anchor="middle" fill="{txt}" font-size="13" font-weight="700">{e(t)}</text>')
    d.o[n0:]=['<g class="el">'+''.join(d.o[n0:])+'</g>']
def pill(cx,y,w,t):
    d.raw('<g class="el">'+f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="40" rx="20" fill="{CARD}" stroke="{LINE}" stroke-width="1.6"/><text x="{cx}" y="{y+25}" text-anchor="middle" fill="{FG}" font-size="13" font-weight="700">{e(t)}</text>'+'</g>')
def dia(cx,cy,t,hw=92):
    d.raw('<g class="el">'+f'<polygon points="{cx},{cy-32} {cx+hw},{cy} {cx},{cy+32} {cx-hw},{cy}" fill="{CARD}" stroke="{LINE}" stroke-width="1.6"/><text x="{cx}" y="{cy+4}" text-anchor="middle" fill="{FG}" font-size="12.5" font-weight="700">{e(t)}</text>'+'</g>')
A=120; T=410  # centro das raias Aluno e Time SkySpell
# início
pill(A,62,190,'Topa testar o método')
step(305,53,210,'1 · Entrevista','20 a 30 min, sem mostrar a solução')
d.arrow([(215,82),(305,82)],'combina',260,74)
step(305,150,210,'2 · Dia 1: sondagem','contexto, 5 frases lidas, 1 ditado')
d.arrow([(T,111),(T,150)])
step(25,150,190,'Faz a sondagem',None,PERSON)
d.arrow([(305,179),(215,179)],'pede',260,171)
step(825,150,200,'Linha de base','Dia 1 registrado',RECORD,RECORD_TXT)
d.arrow([(515,190),(825,190)],'registra',670,182)
# preparar sessão
step(305,250,210,'3 · Prepara a sessão','2 frases autorais + 3 do Caderno')
d.arrow([(T,208),(T,250)])
step(595,250,200,'Azure AI Speech','áudio normal e devagar',EXT)
d.arrow([(515,268),(595,268)],'texto',555,260)
d.arrow([(595,292),(515,292)],'MP3',555,310)
# enviar
step(305,350,210,'4 · Envia a sessão','check-in de memória + ditado')
d.arrow([(T,308),(T,350)])
step(595,350,200,'WhatsApp','áudios da sessão',EXT)
d.arrow([(515,379),(595,379)])
step(25,440,190,'Escreve o ditado','corretor desligado',PERSON)
d.arrow([(695,408),(695,425),(120,425),(120,440)],'entrega',400,419)
step(25,530,190,'Responde o Termômetro','fácil, moderado ou difícil',PERSON)
d.arrow([(A,498),(A,530)])
# correção
step(305,530,210,'5 · Corrige e classifica','Ouvido, Português, Juntou, Outro')
d.arrow([(215,559),(305,559)],'manda',260,551)
step(825,530,200,'Uma linha por palavra','erro, grupo A/B, Termômetro',RECORD,RECORD_TXT)
d.arrow([(515,559),(825,559)],'registra',670,551)
step(305,625,210,'6 · Responde o porquê','em português, até 1 dia depois')
d.arrow([(T,588),(T,625)])
step(25,625,190,'Recebe a correção',None,PERSON)
d.arrow([(305,654),(215,654)])
dia(T,745,'Termômetro × acerto')
d.arrow([(T,683),(T,713)])
d.lbl(T+100,705,'difícil e errou: explica de outro jeito','start')
d.lbl(T+100,719,'fácil e acertou: avança','start')
dia(T,850,'Fim da semana 4?')
d.arrow([(T,777),(T,818)],'ajusta a próxima',T+8,800,'start')
d.arrow([(T-92,850),(270,850),(270,279),(305,279)],'não: próxima sessão',262,846,'end',label2='(3 por semana)')
# revisões
step(305,930,210,'7 · Revisões','palavras erradas voltam')
d.arrow([(T,882),(T,930)],'sim',T+8,908,'start')
step(825,930,200,'D+1, D+3, D+7, D+30','certo ou errado',RECORD,RECORD_TXT)
d.arrow([(515,959),(825,959)],'mede',670,951)
step(305,1030,210,'8 · Dia 30','refaz a sondagem')
d.arrow([(T,988),(T,1030)])
step(25,1030,190,'Dia 1 × Dia 30','na própria voz',PERSON)
d.arrow([(305,1059),(215,1059)],'mostra',260,1051)
step(305,1130,210,'9 · Semana 5: mede o OKR','KR1 a KR4')
d.arrow([(T,1088),(T,1130)])
step(825,1130,200,'KRs calculados','consolidação e diferença A×B',RECORD,RECORD_TXT)
d.arrow([(825,1159),(515,1159)],'resultado',670,1151)
dia(T,1260,'Diferencial provado?',hw=100)
d.arrow([(T,1188),(T,1228)])
pill(695,1240,200,'Seguir: app PWA')
d.arrow([(T+100,1260),(595,1260)],'sim',560,1252)
pill(T,1360,250,'Parar: volta ao Discovery')
d.arrow([(T,1292),(T,1360)],'parar',T+8,1330,'start')
d.arrow([(T-100,1260),(285,1260),(285,295),(305,295)],'ajustar: refaz o MVP',262,1256,'end',label2='a partir do passo 3')
d.save('fluxo-dinamico-mvp')

# ===== Nível 1 · App (hipótese) =====
d=S(1200,600,'Diagrama de contexto do app, hipótese: o aluno usa o app SkySpell (PWA), que usa a Azure AI Speech, um modelo de linguagem em aberto e a notificação do navegador.')
d.box(60,60,230,110,'Aluno','Pessoa',['estuda pelo navegador','ou pela Tela de Início'],PERSON,person=True)
d.box(450,230,300,140,'SkySpell · App','Hipótese · PWA',['ditado com diagnóstico, Termômetro,','Caderno de Erros e evolução real','(depois da decisão da semana 5)'],SYSTEM,dashed=True)
d.box(910,60,230,110,'Azure AI Speech','Sistema externo',['áudio das frases e pronúncia','por fonema (depois do MVP)'],EXT)
d.box(910,250,230,110,'Modelo de linguagem','Hipótese',['fornecedor e custo por','aluno em aberto (D4)'],EXT,dashed=True)
d.box(910,420,230,110,'Notificação do navegador','Sistema externo',['lembretes D+7 e D+30;','no iPhone, só na Tela de Início'],EXT)
d.arrow([(240,170),(450,260)],'usa',330,215)
d.arrow([(750,260),(910,140)],'pede áudio e',830,180,'start',label2='avaliação de pronúncia')
d.arrow([(750,300),(910,305)],'explicações?',830,296,dash=True)
d.arrow([(750,350),(910,470)],'agenda lembretes',820,430,'start')
d.arrow([(910,500),(175,500),(175,170)],'notifica',540,492)
legend(d,60,560)
d.save('n1-contexto-app')

# ===== Quadro: etapas do projeto × níveis C4 =====
d=S(1200,560,'Quadro que cruza as etapas do projeto com os níveis do C4: o MVP tem contexto, containers e fluxo desenhados; a decisão da semana 5 é o portão; o app tem só o contexto como hipótese, e os níveis 2 e 3 vêm depois.')
cols=[(240,300,'MVP Mágico de Oz','agora · semanas 0 a 5',CONT),(560,280,'Decisão da semana 5','o portão',None),(860,300,'App PWA','depois, se a decisão for seguir',SYSTEM)]
rows=[('Nível 1 · Contexto','quem usa e com quem conversa'),('Nível 2 · Containers','as partes do sistema'),('Nível 3 · Componentes','o miolo de cada parte'),('Fluxo dinâmico','a ordem dos passos')]
d.raw(f'<text x="40" y="40" fill="{FG}" font-size="18" font-weight="700">Como a ordem da Tera cruza com o C4</text>')
d.raw(f'<text x="40" y="64" fill="{MUTED}" font-size="13">Cada nível do C4 só é desenhado quando a etapa do projeto chega nele. Primeiro validar, depois construir.</text>')
y0=96
for x,w,t,sub,c in cols:
    fill,bd={CONT:(CONT,LINE),SYSTEM:(SYSTEM,'#A0B300'),None:(PERSON,PERSON)}[c]
    tc='#fff' if c is None else FG
    d.raw(f'<rect x="{x}" y="{y0}" width="{w}" height="56" rx="12" fill="{fill}" stroke="{bd}" stroke-width="1.5"/><text x="{x+w/2}" y="{y0+24}" text-anchor="middle" fill="{tc}" font-size="14" font-weight="700">{e(t)}</text><text x="{x+w/2}" y="{y0+42}" text-anchor="middle" fill="{tc}" font-size="11.5" opacity=".85">{e(sub)}</text>')
cells={
 0:[('ok','Desenhado','Aluno, Time, WhatsApp, Azure'),('gate','Decide se o app entra','KR1 e KR2 respondem'),('hyp','Hipótese','PWA, Azure, LLM, notificação')],
 1:[('ok','Desenhado','roteiro, áudios, planilha, regras'),('gate',' ',''),('wait','Depois da semana 5','front-end, back-end, banco')],
 2:[('na','Não se aplica','o MVP não tem software próprio'),('gate',' ',''),('wait','Depois do nível 2','motor de diagnóstico, Termômetro')],
 3:[('ok','Desenhado','do convite à semana 5'),('gate',' ',''),('wait','Depois da semana 5','a jornada dentro do app')],
}
sty={'ok':('#FFFFFF',LINE,FG),'hyp':('#FFFFFF','#A0B300',FG),'wait':('#F5F5F5','#C7C7C7',MUTED),'na':('#F5F5F5','#E5E5E5','#8A8A8A'),'gate':('#F5F5F5','#C7C7C7',FG)}
for i,(rt,rs) in enumerate(rows):
    y=y0+76+i*96
    d.raw(f'<text x="40" y="{y+34}" fill="{FG}" font-size="14" font-weight="700">{e(rt)}</text><text x="40" y="{y+52}" fill="{MUTED}" font-size="11.5">{e(rs)}</text>')
    for j,(x,w,_,_,_) in enumerate(cols):
        k,t,sub=cells[i][j]
        fill,stroke,txt=sty[k]
        if k=='gate':
            if i==0:
                d.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{96*4-16}" rx="10" fill="{fill}" stroke="{stroke}" stroke-dasharray="6 4"/>')
                d.raw(f'<path d="M{x+w/2} {y+130} L{x+w/2+40} {y+170} L{x+w/2} {y+210} L{x+w/2-40} {y+170} Z" fill="#DFFF00" stroke="#A0B300" stroke-width="1.5"/>')
                d.raw(f'<text x="{x+w/2}" y="{y+40}" text-anchor="middle" fill="{txt}" font-size="13" font-weight="700">Seguir, ajustar ou parar</text>')
                d.raw(f'<text x="{x+w/2}" y="{y+60}" text-anchor="middle" fill="{txt}" font-size="11.5">Só com &quot;seguir&quot; o app</text><text x="{x+w/2}" y="{y+75}" text-anchor="middle" fill="{txt}" font-size="11.5">ganha os níveis 2 e 3</text>')
                d.raw(f'<text x="{x+w/2}" y="{y+268}" text-anchor="middle" fill="{txt}" font-size="11.5">KR1: consolidação em D+7</text><text x="{x+w/2}" y="{y+284}" text-anchor="middle" fill="{txt}" font-size="11.5">KR2: diferença do método</text>')
            continue
        dash=' stroke-dasharray="6 4"' if k in ('hyp','wait') else ''
        d.raw(f'<rect x="{x}" y="{y}" width="{w}" height="80" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>')
        icon={'ok':'✓','hyp':'?','wait':'→','na':'—'}[k]
        d.raw(f'<text x="{x+w/2}" y="{y+34}" text-anchor="middle" fill="{txt}" font-size="14" font-weight="700">{icon}  {e(t)}</text><text x="{x+w/2}" y="{y+56}" text-anchor="middle" fill="{MUTED}" font-size="11.5">{e(sub)}</text>')
d.save('cruzamento-etapas-c4')
print('Diagramas gerados em', SAIDA)

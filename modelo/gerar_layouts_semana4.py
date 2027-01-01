import pathlib
# Gera os layouts da semana de 05 a 11/01/2027 (.dc.html nesta pasta). Renderize com render_semana4.py.
M=pathlib.Path(__file__).parent
HEAD='''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&amp;family=Inter:wght@400;500;600&amp;display=swap">
<style>
body{margin:0}
a{color:#1E4FE0}a:hover{color:#0A1B45}
</style>
</helmet>
'''
TAIL='''
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1080,"height":1350}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>'''
P="font-family: Poppins, sans-serif"
def svg(paths,c='#3DD5F3',s=44,w=2): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0">{paths}</svg>'
ROBO='<img src="mascotes/legisvote360.png" alt="Robô mascote do LegisVote360" style="display: block; height: auto; %s">'
LEGIBO='<img src="mascotes/legibo.png" alt="Legibô, mascote do Portal Legis" style="display: block; height: auto; %s">'
CHECK='<path d="M5 12.5l4.5 4.5L19 7.5"/>'
DOC='<path d="M4 4h12l4 4v12H4z"/><path d="M8 10h8M8 14h8M8 18h5"/>'
TELA='<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>'
OLHO='<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
FALA='<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>'
URNA='<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>'
RELOGIO='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
ARROW='<path d="M5 12h14M13 6l6 6-6 6"/>'
def foot(c,l,r): return f'<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: {c}"><p style="margin: 0; font-weight: 600">{l}</p><p style="margin: 0">{r}</p></div>'
BOX="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; font-family: Inter, sans-serif; padding: 88px; display: flex; flex-direction: column"
L={}

# 05/01 Por dentro do LegisVote360: voto eletrônico pelo tablet (fundo azul)
def chip(icon,t): return f'<div style="display: flex; align-items: center; gap: 18px; background: #13286A; border-radius: 24px; padding: 22px 26px">{svg(icon,"#3DD5F3",40)}<p style="margin: 0; font-size: 28px; line-height: 1.35; color: #FFFFFF">{t}</p></div>'
L['VotoTablet']=('Por dentro do LegisVote360: voto eletrônico pelo tablet',f'''<div style="{BOX}; background: #1E4FE0; color: #FFFFFF; gap: 34px">
<p style="margin: 0; align-self: flex-start; background: #FFFFFF; color: #1E4FE0; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 2px">POR DENTRO DO LEGISVOTE360</p>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 80px; line-height: 1.05; letter-spacing: -1.5px">Voto eletrônico: cada vereador vota pelo tablet.</h1>
<div style="display: flex; flex-direction: column; gap: 18px; align-self: flex-start">
{chip(URNA,'Cada voto registrado no sistema')}
{chip(TELA,'Resultado exibido no Painel ao Vivo')}
</div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; margin-top: auto">
<div style="width: 470px; flex-shrink: 0; box-sizing: border-box; background: #0A1B45; border-radius: 40px; padding: 24px; box-shadow: 0 24px 48px rgba(10,27,69,0.35)">
<div style="background: #FFFFFF; border-radius: 20px; padding: 28px 30px 30px; display: flex; flex-direction: column; gap: 18px; color: #0A1B45">
<p style="margin: 0; {P}; font-weight: 700; font-size: 28px">Votação</p>
<div style="display: flex; flex-direction: column; gap: 10px; background: #EAF1FF; border-radius: 18px; padding: 18px 20px"><div style="width: 80%; height: 12px; border-radius: 6px; background: #9DB5EE"></div><div style="width: 55%; height: 12px; border-radius: 6px; background: #D5E2FF"></div></div>
<p style="margin: 6px 0 0; display: flex; align-items: center; justify-content: center; gap: 12px; background: #1E4FE0; color: #FFFFFF; border-radius: 999px; padding: 18px; {P}; font-weight: 700; font-size: 26px">{svg(CHECK,'#3DD5F3',30,2.6)}Confirmar voto</p>
</div></div>
{ROBO % 'width: 330px; flex-shrink: 0'}
</div>
{foot('#DCE7FF','@ecolegis360','legisvote360.com')}
</div>''')

# 06/01 Transparência: via de mão dupla (fundo branco, fluxo)
def passo(bg,fg,sub,icon,ic,lab,t): return f'<div style="background: {bg}; color: {fg}; border-radius: 32px; padding: 32px 36px; display: flex; align-items: center; gap: 28px"><div style="width: 88px; height: 88px; flex-shrink: 0; border-radius: 26px; background: {ic}; display: flex; align-items: center; justify-content: center">{svg(icon,"#3DD5F3",48)}</div><div><p style="margin: 0; {P}; font-weight: 600; font-size: 22px; letter-spacing: 3px; color: {sub}">{lab}</p><p style="margin: 6px 0 0; {P}; font-weight: 700; font-size: 38px; line-height: 1.15">{t}</p></div></div>'
SETA=f'<div style="display: flex; justify-content: flex-start; padding-left: 64px">{svg("<path d=\'M12 4v16M6 14l6 6 6-6\'/>","#1E4FE0",46,2.4)}</div>'
L['TransparenciaMaoDupla']=('Transparência: uma via de mão dupla',f'''<div style="{BOX}; background: #FFFFFF; color: #0A1B45; gap: 28px">
<div style="display: flex; align-items: center; gap: 16px">{svg(OLHO,'#1E4FE0',40)}<p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">TRANSPARÊNCIA</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 80px; line-height: 1.05; letter-spacing: -1.5px">Transparência é uma via de mão dupla.</h1>
<div style="display: flex; flex-direction: column; gap: 12px; margin-right: 250px; margin-top: 10px">
{passo('#EAF1FF','#0A1B45','#1E4FE0',DOC,'#1E4FE0','A CÂMARA','Publica o que faz')}
{SETA}
{passo('#0A1B45','#FFFFFF','#3DD5F3',OLHO,'#1E4FE0','O CIDADÃO','Acompanha e participa')}
</div>
<p style="margin: auto 0 0; {P}; font-weight: 700; font-size: 38px; line-height: 1.2; max-width: 620px">No <span style="color: #1E4FE0">Portal Legis</span>, esse caminho fica mais curto.</p>
{LEGIBO % 'width: 270px; position: absolute; right: 70px; bottom: 150px'}
{foot('#33416B','@ecolegis360','legisvote360.com')}
</div>''')

# 07/01 Legibô explica: maioria simples x maioria absoluta (fundo marinho, linhas)
def linha(bg,fg,sub,lab,t,d): return f'<div style="background: {bg}; color: {fg}; border-radius: 32px; padding: 34px 38px; display: flex; flex-direction: column; gap: 12px"><p style="margin: 0; {P}; font-weight: 600; font-size: 22px; letter-spacing: 3px; color: {sub}">{lab}</p><p style="margin: 0; {P}; font-weight: 800; font-size: 44px; line-height: 1.1">{t}</p><p style="margin: 0; font-size: 29px; line-height: 1.4">{d}</p></div>'
L['MaioriaSimplesAbsoluta']=('Legibô explica: maioria simples x maioria absoluta',f'''<div style="{BOX}; background: #0A1B45; color: #FFFFFF; gap: 34px">
<div style="display: flex; align-items: flex-end; gap: 20px">
<div style="flex: 1; display: flex; flex-direction: column; gap: 30px">
<p style="margin: 0; align-self: flex-start; background: #3DD5F3; color: #0A1B45; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 2px">LEGIBÔ EXPLICA</p>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 74px; line-height: 1.05; letter-spacing: -1.5px">Maioria simples x maioria absoluta</h1>
</div>
{LEGIBO % 'width: 240px; flex-shrink: 0'}
</div>
<div style="display: flex; flex-direction: column; gap: 22px">
{linha('#FFFFFF','#0A1B45','#1E4FE0','MAIORIA SIMPLES','Conta os presentes','A maioria dos votos dos vereadores presentes, com quórum garantido.')}
{linha('#1E4FE0','#FFFFFF','#3DD5F3','MAIORIA ABSOLUTA','Conta todos os membros','Mais da metade do total de vereadores da Câmara, presentes ou não.')}
</div>
<div style="display: flex; align-items: center; gap: 18px; margin-top: auto">{svg(DOC,'#3DD5F3',40)}<p style="margin: 0; font-size: 27px; line-height: 1.4; color: #C9D8FF">Qual vale para cada matéria? Veja a Lei Orgânica e o Regimento Interno.</p></div>
{foot('#9DC0FF','@ecolegis360','Salve para consultar depois')}
</div>''')

# 08/01 Solução Inteligente: resultado no telão (fundo claro, antes/depois lado a lado)
def li(c,col,t): return f'<div style="display: flex; align-items: flex-start; gap: 14px">{svg(c,col,34,2.4)}<p style="margin: 0; font-size: 28px; line-height: 1.35">{t}</p></div>'
X='<path d="M6 6l12 12M18 6L6 18"/>'
L['PlacarTelao']=('Solução Inteligente: resultado da votação no telão',f'''<div style="{BOX}; background: #EAF1FF; color: #0A1B45; gap: 36px">
<div style="display: flex; align-items: center; gap: 16px"><div style="width: 14px; height: 14px; border-radius: 7px; background: #3DD5F3"></div><p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">SOLUÇÃO INTELIGENTE</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 76px; line-height: 1.05; letter-spacing: -1.5px">Quem está no plenário vê o resultado na hora.</h1>
<div style="display: flex; align-items: stretch; gap: 18px">
<div style="flex: 1; background: #FFFFFF; border-radius: 32px; padding: 32px 30px; display: flex; flex-direction: column; gap: 18px">
<p style="margin: 0; {P}; font-weight: 700; font-size: 22px; letter-spacing: 3px; color: #33416B">ANTES</p>
<p style="margin: 0; {P}; font-weight: 700; font-size: 34px; line-height: 1.15">Resultado só no anúncio</p>
{li(X,'#E0567A','Público depende de ouvir bem')}
{li(X,'#E0567A','Dúvida sobre o placar')}
</div>
<div style="display: flex; align-items: center">{svg(ARROW,'#1E4FE0',44,2.6)}</div>
<div style="flex: 1; background: #0A1B45; color: #FFFFFF; border-radius: 32px; padding: 32px 30px; display: flex; flex-direction: column; gap: 18px">
<p style="margin: 0; {P}; font-weight: 700; font-size: 22px; letter-spacing: 3px; color: #3DD5F3">COM O LEGISVOTE360</p>
<p style="margin: 0; {P}; font-weight: 700; font-size: 34px; line-height: 1.15">Painel ao Vivo no telão</p>
{li(CHECK,'#3DD5F3','Votação exibida para todos')}
{li(CHECK,'#3DD5F3','Resultado claro, na hora')}
</div>
</div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; margin-top: auto">
<p style="margin: 0 0 30px; max-width: 560px; {P}; font-weight: 700; font-size: 36px; line-height: 1.2">Menos dúvida, mais <span style="color: #1E4FE0">confiança</span> no plenário.</p>
{ROBO % 'width: 270px; flex-shrink: 0'}
</div>
{foot('#33416B','@ecolegis360','legisvote360.com')}
</div>''')

# 09/01 Checklist: antes de subir à tribuna (fundo branco, lista numerada)
def item(n,t): return f'<div style="display: flex; align-items: center; gap: 26px; border-bottom: 2px solid #D5E2FF; padding: 0 0 30px"><p style="margin: 0; width: 76px; height: 76px; flex-shrink: 0; border-radius: 38px; background: #1E4FE0; color: #FFFFFF; {P}; font-weight: 800; font-size: 32px; display: flex; align-items: center; justify-content: center">{n}</p><p style="margin: 0; font-size: 36px; line-height: 1.3">{t}</p></div>'
L['ChecklistTribuna']=('Checklist: antes de subir à tribuna',f'''<div style="{BOX}; background: #FFFFFF; color: #0A1B45; gap: 34px">
<div style="position: absolute; left: 0; top: 0; width: 24px; height: 1350px; background: #3DD5F3"></div>
<div style="display: flex; align-items: center; gap: 16px">{svg('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.8h6V4"/><path d="M9 12l2 2 4-4"/>','#1E4FE0',40)}<p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">CHECKLIST</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 76px; line-height: 1.05; letter-spacing: -1.5px; max-width: 880px">Antes de subir à tribuna: 5 dicas</h1>
<div style="display: flex; flex-direction: column; gap: 30px; margin-right: 230px; margin-top: 20px">
{item(1,'Defina o objetivo da sua fala')}
{item(2,'Confira seu tempo no Regimento')}
{item(3,'Tenha documentos em mãos')}
{item(4,'Fale de forma clara e direta')}
{item(5,'Inscreva-se pelo tablet')}
</div>
{ROBO % 'width: 260px; position: absolute; right: 60px; bottom: 150px'}
<div style="margin-top: auto">{foot('#33416B','@ecolegis360','Salve este post')}</div>
</div>''')

# 10/01 Conversa: enquete A/B em colunas (fundo azul, os dois mascotes)
def colab(bg,fg,lbg,lfg,letter,img,t,d,dc): return f'<div style="flex: 1; background: {bg}; color: {fg}; border-radius: 36px; padding: 34px 32px 38px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center"><p style="margin: 0; align-self: flex-start; width: 76px; height: 76px; border-radius: 38px; background: {lbg}; color: {lfg}; {P}; font-weight: 800; font-size: 40px; display: flex; align-items: center; justify-content: center">{letter}</p>{img}<p style="margin: 8px 0 0; {P}; font-weight: 800; font-size: 46px; line-height: 1.1">{t}</p><p style="margin: 0; font-size: 28px; line-height: 1.35; color: {dc}">{d}</p></div>'
L['EnqueteMomento']=('Conversa: qual momento da sessão é mais importante',f'''<div style="{BOX}; background: #1E4FE0; color: #FFFFFF; gap: 40px">
<div style="display: flex; align-items: center; gap: 16px">{svg(FALA,'#3DD5F3',44)}<p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #DCE7FF">CONVERSA</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 76px; line-height: 1.05; letter-spacing: -1.5px">Para você, qual momento da sessão pesa mais?</h1>
<div style="display: flex; gap: 24px; margin-top: auto">
{colab('#FFFFFF','#0A1B45','#1E4FE0','#FFFFFF','A',ROBO % 'height: 240px; width: auto','A tribuna','O debate das ideias.','#33416B')}
{colab('#0A1B45','#FFFFFF','#3DD5F3','#0A1B45','B',LEGIBO % 'height: 240px; width: auto','A votação','A hora da decisão.','#C9D8FF')}
</div>
{foot('#DCE7FF','Responda nos comentários: A ou B?','@ecolegis360')}
</div>''')

# 11/01 Dica do Vereador: pedido de vista (fundo marinho, perguntas e respostas)
def qa(icon,q,a): return f'<div style="display: flex; gap: 26px; align-items: flex-start"><div style="width: 76px; height: 76px; flex-shrink: 0; border-radius: 22px; background: #1E4FE0; display: flex; align-items: center; justify-content: center">{svg(icon,"#3DD5F3",40)}</div><div><p style="margin: 0; {P}; font-weight: 700; font-size: 34px; color: #3DD5F3">{q}</p><p style="margin: 6px 0 0; font-size: 30px; line-height: 1.4; color: #FFFFFF">{a}</p></div></div>'
L['PedidoVista']=('Dica do Vereador: pedido de vista',f'''<div style="{BOX}; background: #0A1B45; color: #FFFFFF; gap: 36px">
<div style="position: absolute; right: -160px; bottom: 260px; width: 520px; height: 520px; border-radius: 260px; background: #13286A"></div>
<p style="margin: 0; position: relative; align-self: flex-start; background: #FFFFFF; color: #0A1B45; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 3px">DICA DO VEREADOR</p>
<div style="position: relative"><h1 style="margin: 0; {P}; font-weight: 800; font-size: 96px; line-height: 1; letter-spacing: -2px">Pedido de vista</h1>
<p style="margin: 16px 0 0; {P}; font-weight: 700; font-size: 42px; line-height: 1.15; color: #9DC0FF">Mais tempo para analisar antes de votar.</p></div>
<div style="position: relative; display: flex; flex-direction: column; gap: 34px; margin-right: 250px; margin-top: 10px">
{qa(DOC,'O que é','Pedido para examinar melhor uma matéria antes da votação.')}
{qa(RELOGIO,'Quando','Durante a discussão, antes de a matéria ser votada.')}
{qa(URNA,'Regras','Prazo e limites estão no Regimento Interno.')}
</div>
{ROBO % 'width: 270px; position: absolute; right: 70px; bottom: 150px'}
<div style="margin-top: auto; position: relative">{foot('#9DC0FF','@ecolegis360','Salve para consultar depois')}</div>
</div>''')

for n,(t,b) in L.items(): (M/f'{n}.dc.html').write_text(HEAD%t+b+TAIL)
print('ok')

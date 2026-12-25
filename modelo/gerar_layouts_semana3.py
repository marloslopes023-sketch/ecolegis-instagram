import pathlib
M=pathlib.Path('/home/claude/ecolegis-instagram/modelo')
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
L={}
# 29/12 Tribuna pelo celular
L['TribunaCelular']=('Por dentro do LegisVote360: inscrição na tribuna pelo celular',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #EAF1FF; font-family: Inter, sans-serif; color: #0A1B45; padding: 88px; display: flex; flex-direction: column; gap: 36px">
<div style="display: flex; align-items: center; gap: 16px"><div style="width: 14px; height: 14px; border-radius: 7px; background: #1E4FE0"></div><p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">POR DENTRO DO LEGISVOTE360</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 80px; line-height: 1.05; letter-spacing: -1.5px">Inscrição na tribuna pelo celular.</h1>
<p style="margin: 0; font-size: 32px; line-height: 1.45; color: #33416B; max-width: 860px">Sem lista de papel: o vereador se inscreve para falar direto do celular.</p>
<div style="display: flex; gap: 20px">
<div style="display: flex; align-items: center; gap: 18px; background: #FFFFFF; border-radius: 24px; padding: 22px 26px">{svg('<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>','#1E4FE0',40)}<p style="margin: 0; font-size: 27px; line-height: 1.35">Inscrição direto do celular</p></div>
<div style="display: flex; align-items: center; gap: 18px; background: #FFFFFF; border-radius: 24px; padding: 22px 26px">{svg(DOC,'#1E4FE0',40)}<p style="margin: 0; font-size: 27px; line-height: 1.35">Adeus à lista de papel</p></div>
</div>
<div style="display: flex; align-items: flex-end; gap: 40px; margin-top: auto">
<div style="width: 380px; flex-shrink: 0; box-sizing: border-box; background: #0A1B45; border-radius: 52px; padding: 18px; box-shadow: 0 24px 48px rgba(10,27,69,0.25)">
<div style="background: #FFFFFF; border-radius: 36px; padding: 26px 28px 28px; display: flex; flex-direction: column; gap: 18px">
<div style="width: 90px; height: 10px; border-radius: 5px; background: #D5E2FF; align-self: center"></div>
<p style="margin: 0; {P}; font-weight: 700; font-size: 30px; color: #0A1B45">Tribuna</p>
<div style="display: flex; align-items: center; gap: 16px; background: #EAF1FF; border-radius: 20px; padding: 18px 20px"><div style="width: 44px; height: 44px; border-radius: 22px; background: #9DB5EE"></div><div style="flex: 1; display: flex; flex-direction: column; gap: 10px"><div style="width: 70%; height: 12px; border-radius: 6px; background: #9DB5EE"></div><div style="width: 45%; height: 12px; border-radius: 6px; background: #D5E2FF"></div></div></div>
<p style="margin: 8px 0 0; display: flex; align-items: center; justify-content: center; gap: 12px; background: #1E4FE0; color: #FFFFFF; border-radius: 999px; padding: 20px; {P}; font-weight: 700; font-size: 26px">{svg(CHECK,'#3DD5F3',30,2.6)}Inscrever-me</p>
</div></div>
<div style="width: 300px"></div>
</div>
{ROBO % 'width: 320px; position: absolute; right: 110px; bottom: 132px'}
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #33416B"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">legisvote360.com</p></div>
</div>''')
# 30/12 Transparência fortalece
def card(icon,t,d): return f'<div style="display: flex; align-items: center; gap: 26px; background: #13286A; border-radius: 28px; padding: 22px 30px"><div style="width: 84px; height: 84px; flex-shrink: 0; border-radius: 24px; background: #1E4FE0; display: flex; align-items: center; justify-content: center">{svg(icon,"#3DD5F3",46)}</div><div><p style="margin: 0; {P}; font-weight: 700; font-size: 34px; color: #FFFFFF">{t}</p><p style="margin: 6px 0 0; font-size: 27px; line-height: 1.35; color: #C9D8FF">{d}</p></div></div>'
L['TransparenciaConfianca']=('Transparência: por que ela fortalece a Câmara',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #0A1B45; font-family: Inter, sans-serif; color: #FFFFFF; padding: 88px; display: flex; flex-direction: column; gap: 32px">
<p style="margin: 0; align-self: flex-start; background: #3DD5F3; color: #0A1B45; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 3px">TRANSPARÊNCIA</p>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 72px; line-height: 1.05; letter-spacing: -1.5px">Por que a transparência fortalece a Câmara?</h1>
<div style="display: flex; flex-direction: column; gap: 22px; margin-right: 0">
{card('<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>','Confiança','O cidadão vê o que é decidido.')}
{card('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M17 7v6M14 10h6"/>','Participação','Quem acompanha, participa mais.')}
{card('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>','Prestação de contas','O trabalho do Legislativo fica à vista.')}
</div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; margin-top: auto">
<p style="margin: 0 0 20px; max-width: 560px; {P}; font-weight: 700; font-size: 38px; line-height: 1.2">No <span style="color: #3DD5F3">Portal Legis</span>, a Câmara fica mais perto do cidadão.</p>
{LEGIBO % 'width: 200px; margin-right: 10px'}
</div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #9DC0FF"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">legisvote360.com</p></div>
</div>''')
# 31/12 Legibô explica: legislatura x sessão legislativa
def col(bg,fg,sub,lab,t,d): return f'<div style="flex: 1; background: {bg}; color: {fg}; border-radius: 36px; padding: 40px 36px; display: flex; flex-direction: column; gap: 18px"><p style="margin: 0; {P}; font-weight: 600; font-size: 22px; letter-spacing: 3px; color: {sub}">{lab}</p><p style="margin: 0; {P}; font-weight: 800; font-size: 44px; line-height: 1.1">{t}</p><p style="margin: 0; font-size: 29px; line-height: 1.4">{d}</p></div>'
L['Legislatura']=('Legibô explica: legislatura x sessão legislativa',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #1E4FE0; font-family: Inter, sans-serif; color: #FFFFFF; padding: 88px; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; align-items: center; justify-content: space-between">
<p style="margin: 0; background: #FFFFFF; color: #1E4FE0; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 2px">LEGIBÔ EXPLICA</p>
</div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 80px; line-height: 1.05; letter-spacing: -1.5px">Legislatura x sessão legislativa</h1>
<div style="display: flex; gap: 24px">
{col('#FFFFFF','#0A1B45','#1E4FE0','LEGISLATURA','4 anos','É o período do mandato dos vereadores.')}
{col('#0A1B45','#FFFFFF','#3DD5F3','SESSÃO LEGISLATIVA','1 ano','É o período anual de trabalho da Câmara.')}
</div>
<div style="display: flex; align-items: flex-end; gap: 30px; margin-top: auto">
<div style="flex: 1; display: flex; flex-direction: column; gap: 22px; margin-bottom: 20px">
<div style="background: #FFFFFF; color: #0A1B45; border-radius: 36px 36px 8px 36px; padding: 30px 36px"><p style="margin: 0; font-size: 32px; line-height: 1.4">Uma legislatura tem <strong>4 sessões legislativas</strong>.</p></div>
<div style="display: flex; align-items: center; gap: 18px">{svg(DOC,'#3DD5F3',40)}<p style="margin: 0; font-size: 26px; line-height: 1.4; color: #E2ECFF">Datas e recesso: veja a Lei Orgânica e o Regimento Interno.</p></div>
</div>
{LEGIBO % 'width: 270px; flex-shrink: 0'}
</div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #CFE0FF"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">Salve para consultar depois</p></div>
</div>''')
# 01/01 Solução: contagem manual
def li(c,t): return f'<div style="display: flex; align-items: center; gap: 18px">{svg(c[0],c[1],36,2.4)}<p style="margin: 0; font-size: 29px; line-height: 1.35">{t}</p></div>'
X=('<path d="M6 6l12 12M18 6L6 18"/>','#E0567A')
OK=(CHECK,'#3DD5F3')
L['ContagemVotos']=('Solução Inteligente: fim da contagem de votos à mão',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #FFFFFF; font-family: Inter, sans-serif; color: #0A1B45; padding: 88px; display: flex; flex-direction: column; gap: 36px">
<div style="display: flex; align-items: center; gap: 16px"><div style="width: 14px; height: 14px; border-radius: 7px; background: #3DD5F3"></div><p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">SOLUÇÃO INTELIGENTE</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 78px; line-height: 1.05; letter-spacing: -1.5px">Ano novo, sem contar votos à mão.</h1>
<div style="background: #EAF1FF; border-radius: 32px; padding: 36px 40px; display: flex; flex-direction: column; gap: 18px">
<p style="margin: 0; {P}; font-weight: 700; font-size: 24px; letter-spacing: 3px; color: #33416B">O PROBLEMA</p>
{li(X,'Contagem manual sujeita a erro')}
{li(X,'Retrabalho para conferir o resultado')}
</div>
<div style="background: #0A1B45; color: #FFFFFF; border-radius: 32px; padding: 36px 40px; display: flex; flex-direction: column; gap: 18px; margin-right: 250px">
<p style="margin: 0; {P}; font-weight: 700; font-size: 24px; letter-spacing: 3px; color: #3DD5F3">A SOLUÇÃO</p>
<p style="margin: 0; {P}; font-weight: 800; font-size: 42px; line-height: 1.1">Voto eletrônico no LegisVote360</p>
{li(OK,'Cada voto registrado no sistema')}
{li(OK,'Resultado na hora, sem recontagem')}
</div>
{ROBO % 'width: 270px; position: absolute; right: 50px; bottom: 140px'}
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #33416B"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">legisvote360.com</p></div>
</div>''')
# 02/01 Checklist início do ano
def ck(n,t): return f'<div style="display: flex; align-items: center; gap: 24px; background: #FFFFFF; color: #0A1B45; border-radius: 24px; padding: 28px 30px"><div style="width: 56px; height: 56px; flex-shrink: 0; border-radius: 16px; background: #1E4FE0; display: flex; align-items: center; justify-content: center">{svg(CHECK,"#3DD5F3",34,2.6)}</div><p style="margin: 0; font-size: 32px; line-height: 1.3">{t}</p></div>'
L['ChecklistInicio']=('Checklist: começando o ano legislativo',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #0A1B45; font-family: Inter, sans-serif; color: #FFFFFF; padding: 88px; display: flex; flex-direction: column; gap: 34px">
<div style="display: flex; align-items: flex-end; gap: 20px">
<div style="flex: 1; display: flex; flex-direction: column; gap: 30px">
<div style="display: flex; align-items: center; gap: 16px">{svg('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.8h6V4"/><path d="M9 12l2 2 4-4"/>','#3DD5F3',40)}<p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #9DC0FF">CHECKLIST</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 72px; line-height: 1.05; letter-spacing: -1.5px">Começando o ano legislativo: 5 passos</h1>
</div>
{ROBO % 'width: 230px; flex-shrink: 0'}
</div>
<div style="display: flex; flex-direction: column; gap: 22px; margin-top: 16px">
{ck(1,'Revise o Regimento Interno')}
{ck(2,'Confira o calendário de sessões')}
{ck(3,'Organize a pauta da primeira sessão')}
{ck(4,'Teste os equipamentos do plenário')}
{ck(5,'Atualize as informações públicas da Câmara')}
</div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #9DC0FF"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">Salve este post</p></div>
</div>''')
# 03/01 Enquete A/B horizontal
def opt(bg,fg,lbg,letter,img,t,d,dc): return f'<div style="position: relative; background: {bg}; color: {fg}; border-radius: 36px; padding: 28px 40px 28px 36px; display: flex; align-items: center; gap: 30px; height: 310px; box-sizing: border-box"><p style="margin: 0; width: 80px; height: 80px; flex-shrink: 0; border-radius: 40px; background: {lbg}; color: {fg if bg!="#EAF1FF" else "#1E4FE0"}; {P}; font-weight: 800; font-size: 42px; display: flex; align-items: center; justify-content: center">{letter}</p><div style="flex: 1"><p style="margin: 0; {P}; font-weight: 700; font-size: 42px; line-height: 1.12">{t}</p><p style="margin: 10px 0 0; font-size: 27px; line-height: 1.4; color: {dc}">{d}</p></div>{img}</div>'
L['EnqueteAcompanhar']=('Conversa: como você prefere acompanhar a Câmara',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #FFFFFF; font-family: Inter, sans-serif; color: #0A1B45; padding: 88px; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; align-items: center; gap: 16px">{svg('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>','#1E4FE0',44)}<p style="margin: 0; {P}; font-weight: 600; font-size: 26px; letter-spacing: 6px; color: #1E4FE0">CONVERSA</p></div>
<h1 style="margin: 0; {P}; font-weight: 800; font-size: 78px; line-height: 1.05; letter-spacing: -2px">Como você prefere acompanhar a Câmara?</h1>
<div style="display: flex; flex-direction: column; gap: 26px; margin-top: auto">
{opt('#EAF1FF','#0A1B45','#FFFFFF','A',ROBO % 'width: 175px; flex-shrink: 0','Ao vivo, na sessão','Vendo a votação acontecer.','#33416B')}
{opt('#0A1B45','#FFFFFF','#1E4FE0','B',LEGIBO % 'width: 175px; flex-shrink: 0','Pelo Portal Legis','Na hora que puder, de onde estiver.','#C9D8FF')}
</div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #33416B"><p style="margin: 0; font-weight: 600">Responda nos comentários: A ou B?</p><p style="margin: 0">@ecolegis360</p></div>
</div>''')
# 04/01 Aparte
def st(n,t): return f'<div style="display: flex; gap: 28px; align-items: flex-start; background: #FFFFFF; border-radius: 28px; padding: 30px 34px"><p style="margin: 0; width: 56px; flex-shrink: 0; {P}; font-weight: 800; font-size: 56px; line-height: 1; color: #1E4FE0">{n}</p><p style="margin: 0; font-size: 31px; line-height: 1.4">{t}</p></div>'
L['Aparte']=('Dica do Vereador: aparte',f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: #EAF1FF; font-family: Inter, sans-serif; color: #0A1B45; padding: 88px; display: flex; flex-direction: column; gap: 38px">
<div style="position: absolute; right: -120px; top: -120px; width: 420px; height: 420px; border-radius: 210px; background: #D5E2FF"></div>
<p style="margin: 0; position: relative; align-self: flex-start; background: #0A1B45; color: #FFFFFF; border-radius: 999px; padding: 12px 28px; {P}; font-weight: 600; font-size: 26px; letter-spacing: 3px">DICA DO VEREADOR</p>
<div style="position: relative"><h1 style="margin: 0; {P}; font-weight: 800; font-size: 96px; line-height: 1; letter-spacing: -2px; color: #1E4FE0">Aparte</h1>
<p style="margin: 16px 0 0; {P}; font-weight: 700; font-size: 44px; line-height: 1.15">Como intervir no discurso de um colega.</p></div>
<div style="display: flex; flex-direction: column; gap: 20px; margin-top: auto">
{st(1,'Peça licença ao orador: ele pode aceitar ou não.')}
{st(2,'Seja breve e fale sobre o assunto em debate.')}
<div style="display: flex; align-items: flex-end; gap: 24px">
<div style="flex: 1">{st(3,'O Regimento Interno define o tempo e quando o aparte não é permitido.')}</div>
{ROBO % 'width: 240px; flex-shrink: 0'}
</div>
</div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #33416B"><p style="margin: 0; font-weight: 600">@ecolegis360</p><p style="margin: 0">Salve para consultar depois</p></div>
</div>''')
for n,(t,b) in L.items(): (M/f'{n}.dc.html').write_text(HEAD%t+b+TAIL)
print('ok')

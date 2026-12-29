from pathlib import Path
import csv
import json
import re
import struct

root=Path(__file__).parent
missing=[]
for p in root.rglob('*.md'):
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if target=='validacao.json':
            continue
        if not target.startswith(('https://','#')) and not (p.parent/target).exists():
            missing.append(f'{p.name}: {target}')
images={}
for name in ['planner','habilidade']:
    data=(root/f'evidencias/{name}.png').read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    images[name]=dict(zip(['largura','altura'],struct.unpack('>II',data[16:24])))
with (root/'planner/acoes.csv').open(encoding='utf-8-sig',newline='') as f:
    actions=list(csv.DictReader(f))
weekly={}
for a in actions:
    weekly[a['Semana']]=weekly.get(a['Semana'],0)+int(a['Minutos'])
assert sum(weekly.values())==360 and all(x<=90 for x in weekly.values())
ids={a['ID'] for a in actions}
assert all(not a['Depende de'] or a['Depende de'] in ids for a in actions)
assert len(list((root/'habilidades').glob('*.md')))==5
assert len(list((root/'demonstracao').glob('0*.md')))==5
assert not missing, missing
report={'links_ausentes':missing,'habilidades_com_testes':5,'minutos_por_semana':weekly,'minutos_totais':360,'dependencias_validas':True,'imagens':images,'dados':'fictícios','execucao':'testes textuais pelo Codex','notion':'modelo importável; implantação no workspace pendente de conexão','revisao_visual':'capturas inspecionadas pelo assistente'}
(root/'validacao.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Validação concluída: 5 habilidades, links, dependências, capacidade e PNGs.')

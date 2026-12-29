"""Gera documentação, dados fictícios e uma prévia local sem dependências externas."""
from pathlib import Path
import csv
import html
import json

ROOT = Path(__file__).parent
def write(name, text):
    p = ROOT/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip()+'\n', encoding='utf-8')

skills = [
('01-esclarecer-objetivo', 'Esclarecer e registrar o objetivo',
 'Quando o pedido estiver vago ou começar um novo ciclo.',
 'Pergunte pelo resultado observável, motivo, prazo, ponto de partida, recursos e limites. Faça no máximo seis perguntas em um bloco. Não preencha lacunas como fatos. Se o usuário pedir uma simulação, identifique cada hipótese. Só consolide um objetivo após receber as respostas.',
 'Objetivo, indicador, linha de base, meta, prazo, restrições e dúvidas abertas.',
 'Quero aprender planilhas.',
 'Qual resultado quer produzir? Qual prazo? O que já sabe? Quanto tempo semanal pode reservar? Quais recursos tem? Como vai verificar que aprendeu?',
 'Dados fictícios fornecidos no caso: quatro semanas, nível iniciante, três sessões de 30 minutos por semana, LibreOffice Calc e uma planilha de estoque com 10 itens. Sucesso: 8 de 10 operações corretas em um checklist, sem consultar o tutorial.',
 'O-01: em quatro semanas, construir uma planilha de estoque de 10 itens e acertar pelo menos 8 de 10 operações sem consultar o tutorial. Linha de base: iniciante; pontuação inicial não medida. Capacidade: 90 minutos por semana. Recurso: LibreOffice Calc. Falta medir o desempenho inicial; não assumir pontuação zero.'),
('02-plano-acao', 'Transformar o objetivo em plano de ação',
 'Após existir um objetivo com critério de sucesso e restrições.',
 'Divida em entregas verificáveis. Cada ação deve ter ID, objetivo associado, semana, duração estimada, dependência e definição de pronto. Respeite o orçamento total informado. Se não couber, reduza escopo ou proponha novo prazo para aprovação. Estimativas são sugestões, não garantias.',
 'Tabela de ações, dependências, evidências e soma do esforço.',
 'Planeje o objetivo O-01 com 90 minutos por semana durante quatro semanas.',
 'Criar uma ação longa chamada estudar planilhas.',
 'Refinamento: a instrução final exige entregas pequenas e soma de esforço, evitando uma ação impossível de verificar.',
 'A-01 semana 1: cadastrar 10 itens, 60 min. A-02 semana 1: testar três cálculos, 30 min, depende de A-01. A-03 semana 2: implementar entradas e saídas, 90 min, depende de A-02. A-04 semana 3: criar resumo e alertas, 90 min, depende de A-03. A-05 semana 4: executar checklist de 10 operações e corrigir erros, 90 min, depende de A-04. Total estimado: 360 min; nenhuma semana supera 90 min.'),
('03-adaptar-rotina', 'Adaptar o plano à rotina',
 'Quando houver plano de ação e disponibilidade explícita.',
 'Peça dias, duração e compromissos fixos se faltarem. Distribua as ações nas janelas informadas sem criar eventos externos. Divida ações grandes em sessões. Calcule a capacidade semanal e reserve uma alternativa. Não duplique tempo em sessões de reposição; mover uma sessão não aumenta capacidade.',
 'Agenda sugerida, vínculo das sessões às ações e regra de reposição.',
 'Disponibilidade fictícia: terça e quinta às 19h, sábado às 10h, 30 minutos por sessão. Domingo às 10h pode substituir sábado.',
 'O plano tem ações de 90 minutos e a rotina tem blocos de 30 minutos.',
 'Refinamento: dividir ações em sessões e explicitar que domingo é substituição, não uma quarta sessão.',
 'Semana 1: terça A-01 cadastro inicial; quinta A-01 completar 10 itens; sábado A-02 testar cálculos. Semanas 2 e 3: terça, quinta e sábado em três partes de A-03 e A-04, respectivamente. Semana 4: terça preparar teste; quinta executar; sábado corrigir e repetir, todas em A-05. Domingo às 10h substitui somente a sessão de sábado caso necessário. Capacidade: 3 × 30 = 90 min/semana.'),
('04-obstaculos-alternativas', 'Antecipar obstáculos e definir alternativas',
 'Antes de iniciar ou quando surgir um bloqueio.',
 'Identifique riscos ligados ao plano. Para cada um registre sinal observável, prevenção, alternativa, impacto e ponto de decisão humana. Não atribua probabilidades sem dados. Não aumente prazo ou reduza meta silenciosamente.',
 'Tabela de riscos com gatilho e plano alternativo.',
 'O-01: pode faltar internet, a sessão de sábado pode ser perdida e fórmulas podem gerar erros.',
 'Recursos: Calc instalado e arquivo de prática local; domingo disponível para substituir sábado.',
 'A alternativa deve caber nas mesmas três sessões semanais.',
 'R-01 sem internet ao iniciar: usar arquivo e instruções salvos localmente; se faltarem, registrar dúvida e praticar cadastro. R-02 sábado indisponível: mover a sessão para domingo; se ambos falharem, registrar 30 min de déficit e replanejar com aprovação. R-03 resultado incorreto em dois testes: usar os últimos 10 min da sessão para isolar fórmula em três linhas; se continuar, registrar bloqueio, sem declarar a ação concluída.'),
('05-revisar-progresso', 'Revisar o progresso',
 'Ao fim de cada semana ou após um bloqueio.',
 'Peça planejado, realizado e evidências. Separe execução, resultado e hipótese. Calcule percentuais com denominador explícito. Não transforme tempo estudado em prova de domínio. Replaneje dentro da capacidade e solicite decisão se precisar mudar meta ou prazo. Evite contar de novo ações já concluídas.',
 'Resumo de progresso, desvio, aprendizado, próxima semana e decisão pendente.',
 'Fim da semana 1 fictícia: A-01 concluída e arquivo com 10 itens conferido. A-02 não iniciada porque sábado e domingo ficaram indisponíveis. Realizado 60 de 90 min. Ainda não houve teste de domínio.',
 'A-03 da semana 2 tem 90 min e depende de A-02, que falta 30 min.',
 'Não declarar 67% de domínio nem comprimir 120 minutos em uma semana de 90.',
 'Execução da semana: 60/90 = 66,7% do tempo; 1/2 ações da semana concluída. Resultado de aprendizagem: não medido. Próxima semana proposta: A-02 30 min e primeiros 60 min de A-03. Restam 30 min de A-03; o plano completo passa a exigir 390 min de calendário incluindo a sessão perdida. Mantida a capacidade, serão necessários mais 30 min em uma quinta semana ou redução de escopo. Decisão humana pendente: aprovar uma sessão extra na quinta semana ou reduzir escopo. O prazo original não foi alterado automaticamente.')
]

for slug, name, trigger, instructions, fmt, prompt, context, adjustment, response in skills:
    write(f'habilidades/{slug}.md', f'''# {name}

## Descrição e gatilho
{trigger}

## Instruções reutilizáveis
{instructions}

## Formato de saída
{fmt}

## Entradas variáveis
Objetivo, situação atual, recursos, prazo, capacidade e evidências fornecidas pelo usuário. Não depende do objetivo de planilhas.

## Teste executado
Veja [entrada, resposta e conferência](../demonstracao/{slug}.md).
''')
    write(f'demonstracao/{slug}.md', f'''# Teste: {name}

Execução textual pelo assistente Codex nesta entrega. Dados fictícios; não é transcrição de uma sessão do Notion AI ou do ChatGPT.

## Entrada
{prompt}

## Contexto complementar do teste
{context}

## Ajuste ou caso de borda conferido
{adjustment}

## Resposta da habilidade
{response}

## Conferência
Resposta revisada contra as instruções da habilidade. As hipóteses e decisões pendentes permanecem explícitas. Não houve envio de mensagens, alteração de agenda ou aprovação fictícia do usuário.
''')

datasets = {
 'objetivos': (['ID','Nome','Indicador','Meta','Prazo','Status'], [['O-01','Aprender planilhas com estoque fictício','Operações corretas sem tutorial','8 de 10','Fim da semana 4','Em andamento']]),
 'acoes': (['ID','Nome','Objetivo ID','Semana','Minutos','Depende de','Definição de pronto','Status'], [
 ['A-01','Cadastrar itens','O-01',1,60,'','10 itens com código e quantidade','Concluída'],
 ['A-02','Testar cálculos','O-01',1,30,'A-01','Três cálculos conferidos manualmente','Pendente'],
 ['A-03','Entradas e saídas','O-01',2,90,'A-02','Saldo confere após três movimentações','Pendente'],
 ['A-04','Resumo e alertas','O-01',3,90,'A-03','Resumo e alerta de estoque baixo conferidos','Pendente'],
 ['A-05','Teste de domínio','O-01',4,90,'A-04','Checklist com pelo menos 8 acertos de 10','Pendente']]),
 'rotina': (['ID','Dia','Hora','Minutos','Objetivo ID','Regra'], [
 ['S-01','Terça','19:00',30,'O-01','Sessão regular'],['S-02','Quinta','19:00',30,'O-01','Sessão regular'],['S-03','Sábado','10:00',30,'O-01','Domingo às 10h pode substituir; não somar sessões']]),
 'obstaculos': (['ID','Objetivo ID','Sinal','Alternativa','Decisão'], [
 ['R-01','O-01','Sem internet','Prática local com arquivo salvo','Registrar dúvida sem inventar resposta'],
 ['R-02','O-01','Sábado e domingo indisponíveis','Registrar déficit e replanejar','Aprovar prazo ou escopo'],
 ['R-03','O-01','Dois cálculos incorretos','Isolar fórmula em três linhas','Manter bloqueio se persistir']]),
 'acompanhamento': (['ID','Objetivo ID','Semana','Planejado min','Realizado min','Evidência','Domínio','Decisão pendente'], [
 ['V-01','O-01',1,90,60,'Cenário fictício: cadastro de 10 itens conferido','Não medido','Aprovar 30 min na semana 5 ou reduzir escopo']])
}
for name,(headers,rows) in datasets.items():
    p=ROOT/f'planner/{name}.csv';p.parent.mkdir(exist_ok=True)
    with p.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(headers);w.writerows(rows)

write('planner/LEIA-ME.md', '''# Estrutura do Planner para Notion

Estado atual: modelo importável e prévia local; ainda não criado em um workspace Notion.

| Base | Propriedades principais | Relações a criar após importar |
|---|---|---|
| Objetivos | Nome (Title), ID (Text), Indicador (Text), Meta (Text), Prazo (Text), Status (Status) | Ações, Rotina, Obstáculos, Acompanhamento |
| Ações | Nome (Title), ID (Text), Semana (Number), Minutos (Number), Definição de pronto (Text), Status (Status) | Objetivo → Objetivos; Dependência → Ações |
| Rotina | ID (Title), Dia (Select), Hora (Text), Minutos (Number), Regra (Text) | Objetivo → Objetivos |
| Obstáculos | ID (Title), Sinal (Text), Alternativa (Text), Decisão (Text) | Objetivo → Objetivos |
| Acompanhamento | ID (Title), Semana (Number), Planejado min (Number), Realizado min (Number), Evidência (Text), Domínio (Text), Decisão pendente (Text) | Objetivo → Objetivos |

IDs nos CSVs são chaves textuais de referência. A importação de CSV não cria relações nativas automaticamente; confira os tipos e crie as relações acima manualmente.

## Montagem no Notion
1. Criar uma página chamada Assistente de Planejamento IA — demonstração fictícia.
2. Importar cada CSV desta pasta em uma base distinta e ajustar os tipos conforme a tabela.
3. Criar as relações e vincular registros com o mesmo Objetivo ID. Em Ações, conectar também as dependências pelo ID.
4. Criar visualizações: Ações por Status, Ações por Semana, Rotina em tabela e Revisões por Semana.
5. Opcional: adicionar em Acompanhamento uma fórmula de proporção de tempo realizado/planejado, tratando zero como ausência de medição. Esse indicador não mede domínio.
6. Criar cinco páginas de habilidades e copiar as instruções da pasta habilidades. A forma de acionar a IA depende dos recursos disponíveis na conta; as instruções também podem ser usadas como texto em uma conversa.
7. Conferir os dados e capturar o Planner real apenas após a importação. Os prints atuais são da prévia local.

Não há datas pessoais nem compromissos reais: semanas e horários pertencem ao cenário fictício. Não foi configurada automação ou integração com agenda.
''')

write('demonstracao/caso-ficticio.md', '''# Caso fictício: planilhas para controle de estoque

Objetivo de estudo demonstrativo, sem corresponder à rotina pessoal do autor.

- Resultado: construir uma planilha com 10 itens e acertar 8 de 10 operações sem tutorial.
- Prazo inicial: quatro semanas.
- Capacidade: terça e quinta às 19h e sábado às 10h, 30 min por sessão.
- Recurso: LibreOffice Calc e arquivo de prática local, assumidos apenas no cenário.
- Linha de base: iniciante; desempenho inicial não medido.
- Obstáculo testado: perda da sessão de sábado e da alternativa de domingo na semana 1.
- Revisão: 60/90 minutos; a meta de domínio ainda não foi avaliada.

## Checklist de domínio proposto
Uma operação correta vale um ponto: cadastrar item; editar quantidade; somar quantidades; calcular valor por item; calcular total geral; registrar entrada; registrar saída; conferir saldo; filtrar itens; identificar estoque baixo.

Critério: pelo menos oito acertos sem tutorial. O checklist foi definido, mas não aplicado a uma pessoa real. Não há alegação de que o objetivo foi concluído.

## Resultado de supervisão
O assistente identifica que recuperar os 30 minutos perdidos junto ao plano restante ultrapassa a capacidade inicial. Propõe alternativas e deixa a decisão em aberto; não inventa tempo extra nem altera o prazo sem aprovação.
''')

write('INSTRUCOES-DO-ASSISTENTE.md', '''# Instruções gerais do assistente

Você transforma objetivos em ações verificáveis. Use a habilidade correspondente à etapa atual. Antes de planejar, confirme resultado, indicador, prazo, recursos e capacidade. Faça perguntas sobre lacunas; só use hipóteses quando forem explicitamente identificadas como simulação.

Fluxo: esclarecer → planejar → encaixar na rotina → antecipar obstáculos → revisar.

Mantenha o vínculo Objetivo → Ações → Rotina → Evidências. Diferencie fatos fornecidos, sugestões e decisões pendentes. Não confunda esforço com resultado. Não invente fontes, compromissos, medições ou aprovação humana. Não envie mensagens, publique páginas nem altere agenda sem autorização explícita. Se faltar acesso a uma ferramenta, registre a limitação.

Ao revisar, mostre: planejado, realizado, evidência, desvio e próxima decisão. Planos são propostas revisáveis; a pessoa continua no comando.
''')

write('README.md', '''# Assistente de Planejamento com IA

Projeto final da DIO: um método reutilizável para transformar objetivos de estudo, carreira ou negócio em um plano executável, com rotina, alternativas e revisão.

## Problema e diferencial
Objetivos vagos costumam virar listas grandes sem capacidade reservada ou critério de conclusão. Este assistente conecta cada ação a uma evidência e compara o esforço necessário ao tempo disponível. Seu diferencial é explicitar quando o plano deixa de caber na rotina e devolver a decisão de prazo ou escopo à pessoa.

## Estado da entrega e ferramentas
O repositório contém cinco habilidades testadas em texto pelo Codex, demonstração fictícia, cinco bases CSV importáveis, estrutura de relações e prévia local do Planner. **A criação em um workspace Notion está pendente de conexão da conta.** As imagens atuais mostram a prévia local e a resposta registrada; não são prints do Notion nem do ChatGPT.

| Recurso | Uso nesta entrega | Por quê |
|---|---|---|
| Markdown | Documentação, instruções e testes executados | Método legível e reutilizável |
| Codex | Execução textual das cinco habilidades e conferência | Demonstrar o fluxo com dados fictícios |
| Notion | Modelo de cinco bases, tipos, relações e vistas preparado para importação | Centralizar plano, rotina, riscos e revisões; implantação pendente |
| ChatGPT | Instruções compatíveis para copiar em uma conversa; não houve teste nessa interface | Permitir reutilização sem depender de uma única ferramenta |
| GitHub | Versionamento e entrega pública | Compartilhar documentação e evidências |

## Instruções aplicadas
As [instruções gerais](INSTRUCOES-DO-ASSISTENTE.md) definem o fluxo e os limites de autonomia. Cada habilidade contém gatilho, entradas, instruções e formato de resposta. Para usar em uma conversa, cole as instruções gerais, a habilidade desejada e os dados do objetivo. Não é necessária API, chave ou automação.

## Estrutura do Planner
Cinco bases: Objetivos, Ações, Rotina, Obstáculos e Acompanhamento. Todas se ligam ao objetivo; Ações também registra dependências. Os [CSVs e o guia de montagem](planner/LEIA-ME.md) detalham propriedades, tipos e relações. As chaves textuais dos CSVs precisam ser convertidas em relações no Notion após a importação.

![Prévia local do Planner com dados fictícios](evidencias/planner.png)

Abra [a prévia HTML](preview/planner.html) localmente no navegador para visualizar as bases. Ela é uma apresentação estática dos dados e não substitui a implantação no Notion.

## Habilidades e testes

| Habilidade | O que faz | Teste com resposta |
|---|---|---|
| [Esclarecer o objetivo](habilidades/01-esclarecer-objetivo.md) | Pergunta pelo resultado e registra indicadores | [Teste 1](demonstracao/01-esclarecer-objetivo.md) |
| [Montar plano de ação](habilidades/02-plano-acao.md) | Divide em entregas com esforço e dependências | [Teste 2](demonstracao/02-plano-acao.md) |
| [Adaptar à rotina](habilidades/03-adaptar-rotina.md) | Distribui o trabalho nas janelas disponíveis | [Teste 3](demonstracao/03-adaptar-rotina.md) |
| [Antecipar obstáculos](habilidades/04-obstaculos-alternativas.md) | Define gatilhos e alternativas | [Teste 4](demonstracao/04-obstaculos-alternativas.md) |
| [Revisar progresso](habilidades/05-revisar-progresso.md) | Compara evidências e propõe replanejamento | [Teste 5](demonstracao/05-revisar-progresso.md) |

Os testes foram produzidos nesta execução do assistente; os ajustes descritos são revisões das instruções, sem alegar interações anteriores em outras plataformas.

## Demonstração prática
O [caso fictício](demonstracao/caso-ficticio.md) busca aprender planilhas em quatro semanas, com três sessões semanais de 30 minutos. O plano inicial soma 360 minutos e tem cinco ações. A simulação perde 30 minutos na primeira semana. Na revisão, o assistente distingue 66,7% do tempo previsto de domínio do conteúdo, que ainda não foi medido. Recuperar o atraso exige uma decisão humana sobre prazo ou escopo.

![Registro da habilidade de revisão respondendo ao caso fictício](evidencias/habilidade.png)

## Validação e limites
- Cinco habilidades possuem entradas e respostas documentadas.
- Esforço inicial: 360 min = 4 × 90 min; sessão alternativa substitui uma sessão, sem duplicar capacidade.
- Cenário de revisão: 60/90 min na semana 1; aprendizado não medido e decisão de replanejamento em aberto.
- Dados e horários são fictícios. Não há informações pessoais, credenciais ou dados de empresa.
- A conferência de arquivos, imagens e referências está em [validacao.json](validacao.json).
- Falta implantar no Notion conectado e acrescentar prints da ferramenta para completar essa parte do desafio. A entrega não afirma que essa implantação já ocorreu.

## Como reproduzir
1. Leia as instruções gerais e o caso fictício.
2. Execute as cinco habilidades em ordem, usando as entradas dos testes.
3. Importe os CSVs no Notion e ajuste propriedades e relações com o guia.
4. Compare as respostas com os critérios, sem exigir palavras idênticas.
5. Revise o documento e o Planner antes de submeter o link do repositório na DIO.

`python gerar_projeto.py` recria os arquivos e as prévias locais usando somente a biblioteca padrão. Não instala ferramentas nem publica páginas automaticamente.
''')

style='''body{margin:0;background:#eef3f8;color:#182b43;font:16px/1.55 Segoe UI,sans-serif}main{max-width:1320px;margin:35px auto;padding:36px;background:white;border-top:8px solid #157e87}h1{font-size:32px;margin:0}h2{margin-top:30px;color:#126d76}p.note{background:#fff1cd;padding:14px;border-radius:8px}table{border-collapse:collapse;width:100%;font-size:14px}th{background:#e7f1f3;text-align:left}th,td{padding:10px;border:1px solid #d9e2ea}article{padding:22px;background:#f1f6fa;border-left:5px solid #157e87;margin-top:24px}small{color:#586c80}'''
sections=[]
for name,(headers,rows) in datasets.items():
    table='<table><tr>'+''.join('<th>'+html.escape(str(x))+'</th>' for x in headers)+'</tr>'
    table+=''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in rows)+'</table>'
    sections.append('<h2>'+name.capitalize()+'</h2>'+table)
write('preview/planner.html','<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Planner de exemplo</title><style>'+style+'</style><main><small>DIO · ASSISTENTE DE PLANEJAMENTO COM IA</small><h1>Do objetivo à próxima ação</h1><p class="note">Dados fictícios · Prévia local do modelo importável. Esta tela não é o Notion.</p>'+''.join(sections)+'<p>360 min no plano inicial · 90 min por semana · Domínio ainda não medido</p></main></html>')
last=skills[-1]
write('preview/habilidade.html','<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Habilidade em execução</title><style>'+style+'</style><main><small>REGISTRO DE TESTE · EXECUÇÃO TEXTUAL NO CODEX</small><h1>Revisar progresso</h1><p class="note">Caso fictício · Registro da resposta produzida nesta entrega. Não é uma captura do Notion AI ou ChatGPT.</p><h2>Entrada</h2><p>'+html.escape(last[5])+'</p><h2>Restrição</h2><p>'+html.escape(last[6])+'</p><h2>Resposta da habilidade</h2><article>'+html.escape(last[8])+'</article><h2>Conferência</h2><p>Tempo não representa domínio. O déficit não desaparece no replanejamento. A decisão sobre prazo ou escopo permanece com a pessoa.</p></main></html>')
print('Documentação, cinco testes, CSVs e prévias gerados.')

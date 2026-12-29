# Assistente de Planejamento com IA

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

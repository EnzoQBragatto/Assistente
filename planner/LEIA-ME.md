# Estrutura do Planner para Notion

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

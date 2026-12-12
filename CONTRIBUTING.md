# Guia Técnico

## Como a página lê os dados

`data/sheets_loader.js` baixa a aba `raw` da planilha do Google Sheets (como CSV) e monta a lista de disciplinas.
As configurações ficam no topo do arquivo:

| Constante | O que é |
| --- | --- |
| `SHEET_ID` | ID da planilha (o trecho entre `/d/` e `/edit` no link) |
| `SHEET_NAME` | Nome da aba (`raw`) |
| `SHEET_RANGE` | Faixa lida, começando na linha do cabeçalho (`A3:S`) |

A planilha precisa estar compartilhada como **"Qualquer pessoa com o link: Leitor"**. Quem pode editar continua sendo só quem foi autorizado.

Se a leitura falhar, a página usa `data/curriculo.js` e registra o motivo no console do navegador (F12).

## Cuidados ao editar a planilha

- Pode alterar valores e incluir ou remover linhas de disciplinas à vontade.
- **Não** insira linhas acima do cabeçalho (ou ajuste `SHEET_RANGE`).
- **Não** renomeie a aba `raw` nem os títulos das colunas.

## Colunas da planilha

| Coluna | Descrição |
| --- | --- |
| `Item` | Numeração (não é usada pela página) |
| `NATUREZA` | `OBRIGATORIA` ou `ELETIVA` |
| `HABILITACAO` | `EE` (obrigatórias), `ATIVIDADE`, ou o tema da eletiva: `CONTROLE`, `SEP`, `TELECOM` |
| `CÓDIGO` | 3 letras + 3 dígitos, ex.: `CEA038` |
| `DISCIPLINA` | Nome completo |
| `TIPO` | `BASICO` ou `PROFISSIONALIZANTE` |
| `P1` a `P5` | Pré-requisitos, um por célula. Também aceita horas mínimas (`2300h`) e horas de extensão (`200h EX`) |
| `CHS (horas)` | Carga horária total |
| `CHA (h/a)` | Carga em horas-aula (não é usada pela página) |
| `Teoria` / `Prática` | Aulas teóricas e práticas por semana |
| `PER` | Período (1–10). Vazio para eletivas e atividades |
| `NOME CURTO` | Abreviação mostrada nos cards (até ~16 caracteres) |
| `FRASE` | Resumo curto da disciplina |
| `LINK EMENTA` | URL da ementa (se terminar com `/`, o código é acrescentado) |

### Classificação e cores

| NATUREZA | HABILITACAO | TIPO | Grupo | Cor |
| --- | --- | --- | --- | --- |
| `OBRIGATORIA` | `EE` | `BASICO` | Núcleo Básico | Amarelo |
| `OBRIGATORIA` | `EE` | `PROFISSIONALIZANTE` | Profissionalizante | Verde |
| `OBRIGATORIA` | `ATIVIDADE` | — | Atividades | Azul |
| `ELETIVA` | `CONTROLE`, `SEP`, `TELECOM` ou outro | — | Eletivas | Salmão |

Um tema novo de eletiva aparece automaticamente, usando o próprio nome como rótulo (rótulos personalizados em `THEME_LABELS`, no `sheets_loader.js`).

### Avisos

O console do navegador mostra avisos para códigos repetidos e pré-requisitos que não existem na planilha.

## Histórico

A versão anterior, que gerava os dados a partir de um Excel com `data_generator/extract.py`, está guardada na tag `antes-da-limpeza`.

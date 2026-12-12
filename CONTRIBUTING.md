# Guia Técnico

Documentação sobre a estrutura interna do projeto.

## Formato da planilha

A aba `matriz_ufop` contém uma tabela com as disciplinas. O cabeçalho (linha que contém `CÓDIGO`) define as colunas. A posição das colunas não importa; o script as localiza pelo nome.

### Colunas obrigatórias

| Coluna | Descrição |
| --- | --- |
| `TIPO` | `OBRIGATORIA` ou `ELETIVA` |
| `CÓDIGO` | Código da disciplina (padrão: 3 letras + 3 dígitos, ex: `CEA038`) |
| `LEGENDA` | `BASICO` ou `PROFISSIONALIZANTE` (não usada em eletivas/atividades) |
| `PRÉ-REQUISITO` | Pré-requisitos e requisitos de horas (colunas até `CHS`) |
| `CHS` | Carga horária total |
| `AULAS` | Duas colunas: T (teóricas) e P (práticas) |
| `NOME CURTO` | Abreviação mostrada nos cards |
| `DISCIPLINAS` | Nome completo da disciplina |

Colunas opcionais:
- `PER`: Período (1–10)
- `FRASE`: Resumo ou descrição
- `EMENTA`: URL da ementa (se terminar com `/`, o código é acrescentado)
- `TEMA`: Para eletivas (obrigatório); para obrigatórias, indica atividade se for `ATIVIDADE`

### Classificação por tipo

| TIPO | TEMA | LEGENDA | Grupo | Cor |
| --- | --- | --- | --- | --- |
| `OBRIGATORIA` | vazio | `BASICO` | `basico` | Amarelo |
| `OBRIGATORIA` | vazio | `PROFISSIONALIZANTE` | `prof` | Verde |
| `OBRIGATORIA` | `ATIVIDADE` | — | `atividade` | Azul |
| `ELETIVA` | `CONTROLE`, `SEP`, `TELECOM` ou outro | — | `eletiva` | Salmão |

Novos temas de eletivas são criados automaticamente e usam seu próprio nome em título como rótulo (configurável em `THEME_LABELS` no script).

### Validação

O script relata **PROBLEMA** se:
- Código inválido (não segue padrão `ABC123`)
- Eletiva sem `TEMA`
- Pré-requisito referencia disciplina inexistente
- `TIPO` vazio ou inválido
- Disciplina obrigatória sem período
- Disciplina sem carga horária
- Disciplina sem nome curto

Corrija a planilha e rode o script novamente.

## Estrutura do JSON

O arquivo `data/curriculo.json` (e seu equivalente `data/curriculo.js`) contém:

```json
{
  "meta": {
    "source": "matriz curricular-NOVO.xlsx",
    "generatedAt": "2026-12-02T19:28:07+00:00",
    "total": 96
  },
  "groups": {
    "basico": { "label": "Núcleo Básico", "color": "#ffff00" },
    ...
  },
  "themes": [
    { "id": "TELECOM", "label": "Telecomunicações" },
    ...
  ],
  "courses": [
    {
      "code": "CEA038",
      "name": "QUIMICA GERAL",
      "shortName": "QUIM GERAL",
      "group": "basico",
      "legend": "BASICO",
      "theme": "",
      "period": 1,
      "theoryClasses": 2,
      "practiceClasses": 0,
      "hours": 30,
      "prereqs": ["CEA037"],
      "prereqText": "CEA037",
      "minHours": null,
      "minExtensionHours": null,
      "summary": "Conceitos básicos de química",
      "syllabusUrl": "https://...",
      "required": true,
      "order": 1
    },
    ...
  ]
}
```

### Campos de cada disciplina

| Campo | Tipo | Descrição |
| --- | --- | --- |
| `code` | string | Código da disciplina |
| `name` | string | Nome completo |
| `shortName` | string | Abreviação |
| `group` | string | `basico`, `prof`, `eletiva` ou `atividade` |
| `legend` | string | `BASICO`, `PROFISSIONALIZANTE` ou vazio |
| `theme` | string | Tema de eletiva (vazio para obrigatórias) |
| `period` | number ou null | Período sugerido |
| `theoryClasses` | number ou null | Horas de aula teórica |
| `practiceClasses` | number ou null | Horas de aula prática |
| `hours` | number ou null | Carga horária total |
| `prereqs` | array | Códigos de pré-requisitos |
| `prereqText` | string | Texto completo dos pré-requisitos |
| `minHours` | number ou null | Horas de disciplinas cursadas necessárias |
| `minExtensionHours` | number ou null | Horas de extensão necessárias |
| `summary` | string | Descrição breve |
| `syllabusUrl` | string | Link para a ementa |
| `required` | boolean | `true` se obrigatória |
| `order` | number | Ordem de leitura na planilha |

## Como rodar o script

```bash
cd data_generator
python extract.py
```

Para usar uma planilha diferente:

```bash
python extract.py /caminho/da/planilha.xlsx
```

O script verifica:
- Feche a planilha no Excel antes de rodar.
- Requer Python 3.10+.

Resuma na saída (quantas disciplinas por grupo), avisos (linhas repetidas) e problemas (erros de validação). Se houver erro, termina com código 1.

## Fluxo de atualização

1. Edite `data_generator/matrix.xlsx`
2. Rode `python data_generator/extract.py` (do diretório raiz)
3. Verifique `data/curriculo.json` e `data/curriculo.js` foram gerados
4. Commit e push (GitHub Pages será atualizado automaticamente)

# Gerador de Dados — Matriz Curricular

Este diretório contém as ferramentas para converter a planilha da matriz curricular em JSON.

## Arquivos

- `matrix.xlsx` — Planilha com as disciplinas (edite aqui)
- `extract.py` — Script Python para converter em JSON
- `requirements.txt` — Dependências Python

## Como usar

### Primeira execução

```bash
cd data_generator
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..
```

### Gerar JSON

Do diretório raiz do projeto:

```bash
python data_generator/extract.py
```

Isso cria/atualiza:
- `data/curriculo.json`
- `data/curriculo.js`

### Usar outra planilha

```bash
python data_generator/extract.py /caminho/da/minha/planilha.xlsx
```

## Troubleshooting

**"Erro ao abrir a planilha"**
- Feche o arquivo no Excel antes de rodar
- Certifique-se de que salvou as alterações

**"Pré-requisito XXX não existe"**
- Verifique se o código está escrito corretamente na coluna `PRÉ-REQUISITO`
- Certifique-se de que a disciplina existe na planilha com o código correto

**"Sem período" ou "Sem carga horária"**
- Disciplinas obrigatórias devem ter período (1–10) e carga horária
- Eletivas podem ter valores vazios

Veja [../CONTRIBUTING.md](../CONTRIBUTING.md) para mais detalhes sobre o formato da planilha.

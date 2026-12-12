# Matriz Curricular Interativa — Engenharia Elétrica

Visualizador interativo da matriz curricular do curso de Engenharia Elétrica. 

**Acesse a página:** 🔗 [https://deeltufop.github.io/matriz_curricular_ee/](https://deeltufop.github.io/matriz_curricular_ee/)

## Como usar

A aplicação oferece dois modos:

- **Exploração**: Visualize os pré-requisitos e as disciplinas desbloqueadas por cada curso.
- **Simulador**: Teste sua integralização selecionando as disciplinas que já cursou.

Os dados vêm de uma planilha que é convertida para JSON por um script Python.

## Estrutura do projeto

```
├── index.html              ← página interativa
├── data/
│   ├── curriculo.json      ← dados das disciplinas (gerado)
│   └── curriculo.js        ← JSON carregado pela página (gerado)
├── data_generator/         ← ferramentas para atualizar os dados
│   ├── matrix.xlsx         ← planilha com as disciplinas
│   ├── extract.py          ← script para converter em JSON
│   └── requirements.txt
└── README.md
```

## Atualizar os dados

Para adicionar ou alterar disciplinas:

1. Edite `data_generator/matrix.xlsx` (aba `matriz_ufop`)
2. Execute (do diretório raiz):

   ```bash
   # Instalar dependências (primeira vez)
   cd data_generator
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   cd ..

   # Gerar JSON
   python data_generator/extract.py
   ```

3. Commit e push dos arquivos `data/curriculo.json` e `data/curriculo.js`

## Reportar erro

Encontrou um problema? [Abra uma issue no GitHub](https://github.com/deeltufop/matriz_curricular_ee/issues).

## Detalhes técnicos

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para informações sobre o formato da planilha e a estrutura do JSON.

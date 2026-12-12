# Matriz Curricular Interativa — Engenharia Elétrica

Visualizador interativo da matriz curricular do curso de Engenharia Elétrica (UFOP).

**Acesse a página:** 🔗 [https://deeltufop.github.io/matriz_curricular_ee/](https://deeltufop.github.io/matriz_curricular_ee/)

## Como usar

A aplicação oferece dois modos:

- **Exploração**: visualize os pré-requisitos e as disciplinas desbloqueadas por cada disciplina.
- **Simulador**: teste sua integralização selecionando as disciplinas que já cursou.

## De onde vêm os dados

Os dados são lidos **direto de uma planilha do Google Sheets** toda vez que a página abre.
Para alterar uma disciplina, basta editar a planilha: o site passa a mostrar a mudança em alguns minutos, sem commit nem deploy.

Se o Google não responder, a página usa a cópia de reserva `data/curriculo.js`.

## Estrutura do projeto

```
├── index.html              ← página interativa
├── data/
│   ├── sheets_loader.js    ← lê a planilha do Google Sheets
│   └── curriculo.js        ← cópia de reserva dos dados
└── README.md
```

Detalhes sobre o formato da planilha estão em [CONTRIBUTING.md](CONTRIBUTING.md).

## Reportar erro

Encontrou um problema? [Abra uma issue no GitHub](https://github.com/deeltufop/matriz_curricular_ee/issues).

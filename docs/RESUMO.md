# Resumo do Projeto — Matriz Curricular Interativa

## ✅ Organização realizada

### 1. Estrutura de pastas
- **`data_generator/`** — Contém ferramentas para gerar dados
  - `matrix.xlsx` — Planilha com disciplinas
  - `extract.py` — Script Python para converter em JSON
  - `requirements.txt` — Dependências Python
  - `README.md` — Guia de uso

- **`data/`** — Dados gerados (não editar manualmente)
  - `curriculo.json` — Formato canônico
  - `curriculo.js` — Carregado pelo HTML

- **Raiz**
  - `index.html` — Página interativa
  - `README.md` — Documentação principal
  - `CONTRIBUTING.md` — Detalhes técnicos
  - `.gitignore` — Configuração de versionamento

- **`docs/`** — Documentação adicional
  - `GITHUB_PAGES.md` — Como publicar no GitHub Pages

### 2. README melhorado
✅ Resumido e direto  
✅ Link do GitHub Pages no início  
✅ Instruções claras de atualização  
✅ Referência a CONTRIBUTING para detalhes técnicos  

### 3. Aviso de erro no site
✅ Banner amarelo no topo da página com link para reportar erro  
✅ Link direto para o repositório de issues do GitHub  

### 4. Link para GitHub Pages
✅ Adicionado no README.md  
✅ Documentação em `docs/GITHUB_PAGES.md` para ativar  

### 5. Limpeza
❌ Removidos arquivos antigos:
  - `matriz curricular-NOVO.xlsx` (movido para `data_generator/matrix.xlsx`)
  - `requirements.txt` (movido para `data_generator/`)
  - Pasta `tools/` (consolidada em `data_generator/`)

✅ Atualizado `.gitignore` com padrões modernos

## 📊 Arquivos finais

```
matriz_curricular_ee/
├── index.html                    ← página principal
├── README.md                     ← documentação clara e concisa
├── CONTRIBUTING.md               ← detalhes técnicos
├── .gitignore                    ← padrões Git
├── data/
│   ├── curriculo.json            ← dados completos (gerado)
│   └── curriculo.js              ← dados em JS (gerado)
├── data_generator/
│   ├── README.md                 ← guia local
│   ├── matrix.xlsx               ← fonte de dados (editar aqui)
│   ├── extract.py                ← script de conversão
│   └── requirements.txt           ← dependências Python
├── docs/
│   └── GITHUB_PAGES.md           ← instruções de publicação
└── .git/                         ← repositório Git
```

## 🚀 Próximos passos

1. **Commit**: `git add . && git commit -m "Reorganizar projeto para GitHub Pages"`
2. **Push**: `git push origin main`
3. **Publicar**: Ir para Settings > Pages e ativar (ver `docs/GITHUB_PAGES.md`)

## 🔗 URL final

Após ativar GitHub Pages:  
👉 **https://deeltufop.github.io/matriz_curricular_ee/**

## 📝 Notas

- O script `extract.py` está testado e funcionando
- Pode-se editar a planilha normalmente e rodar o script novamente
- Todos os caminhos são relativos, funcionam localmente e no Pages
- O aviso de erro redireciona para issues do repositório

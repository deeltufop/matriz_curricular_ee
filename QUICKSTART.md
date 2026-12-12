# 🎯 Quick Start — Para Novos Contribuidores

Bem-vindo ao projeto! Aqui está tudo que você precisa fazer para começar.

## ⚡ 5 minutos para estar pronto

### 1. Clone o repositório

```bash
git clone https://github.com/deeltufop/matriz_curricular_ee.git
cd matriz_curricular_ee
```

### 2. Veja a página localmente

```bash
# Simplesmente abra no navegador:
index.html
```

Ou use um servidor local:

```bash
python -m http.server 8000
# Acesse: http://localhost:8000
```

### 3. Editar a matriz (opcional)

```bash
# 1. Instale dependências (primeira vez)
cd data_generator
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..

# 2. Edite a planilha
# data_generator/matrix.xlsx

# 3. Gere o JSON
python data_generator/extract.py

# 4. Veja as mudanças (atualizar o navegador)
```

---

## 📚 Documentação

- **[docs/INICIO.md](docs/INICIO.md)** — Guia completo
- **[docs/README.md](docs/README.md)** — Índice de tudo
- **[README.md](README.md)** — Visão geral do projeto
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — Detalhes técnicos

---

## 🚀 Publicar no GitHub Pages

Veja **[docs/GITHUB_PAGES.md](docs/GITHUB_PAGES.md)** para instruções completas.

Resumido:
1. Settings > Pages
2. Source: `main` / `/root`
3. Acesse: https://deeltufop.github.io/matriz_curricular_ee/

---

## 🐍 Ambiente Python

### Windows (PowerShell)

```powershell
cd data_generator
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..
python extract.py
```

### Linux / macOS

```bash
cd data_generator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd ..
python extract.py
```

---

## ❓ Dúvidas?

Consulte:
- **[docs/README.md](docs/README.md)** — Índice completo
- **[docs/CHECKLIST.md](docs/CHECKLIST.md)** — O que foi feito
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — Formato da planilha

---

## 🎉 Pronto!

Agora você está pronto para:
- 👀 Ver a página
- ✏️  Editar a matriz
- 🚀 Publicar online

**Aproveite!** 🚀

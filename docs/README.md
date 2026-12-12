# 📚 Índice de Documentação

Bem-vindo! Aqui está a documentação do projeto **Matriz Curricular Interativa**.

## 🚀 Comece por aqui

👉 **[INICIO.md](INICIO.md)** — Guia de início rápido (5 min read)

## 📖 Documentação Principal

| Arquivo | Descrição |
|---------|-----------|
| [../README.md](../README.md) | Como usar o projeto |
| [../CONTRIBUTING.md](../CONTRIBUTING.md) | Detalhes técnicos (planilha, JSON, schema) |
| [GITHUB_PAGES.md](GITHUB_PAGES.md) | Como publicar no GitHub Pages |

## 📋 Referência

| Arquivo | Descrição |
|---------|-----------|
| [CHECKLIST.md](CHECKLIST.md) | O que foi feito (confirmação) |
| [RESUMO.md](RESUMO.md) | Visão geral do projeto |

## 🔧 Atualizar Dados

Para editar a matriz curricular:

1. Edite: `data_generator/matrix.xlsx`
2. Execute: `python data_generator/extract.py` (do diretório raiz)
3. Commit: `git add data/ && git commit -m "Atualizar matriz"`
4. Push: `git push origin main`

Veja [../data_generator/README.md](../data_generator/README.md) para detalhes.

## 🌐 GitHub Pages

Publicar online:

1. Vá para **Settings > Pages** no GitHub
2. Escolha: `main` / `/root`
3. Aguarde alguns minutos
4. Acesse: https://deeltufop.github.io/matriz_curricular_ee/

Veja [GITHUB_PAGES.md](GITHUB_PAGES.md) para troubleshooting.

## ❓ Dúvidas Frequentes

**P: Onde editar a matriz?**  
R: `data_generator/matrix.xlsx`

**P: Como gerar JSON?**  
R: `python data_generator/extract.py` (do diretório raiz)

**P: O site não aparece?**  
R: Veja [GITHUB_PAGES.md](GITHUB_PAGES.md) — Troubleshooting

**P: Como reportar erro?**  
R: Clique em "Reporte aqui" no site ou abra uma issue no GitHub

---

**Pronto?** Comece por [INICIO.md](INICIO.md)! 🚀

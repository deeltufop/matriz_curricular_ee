# Publicar no GitHub Pages

Este guia explica como publicar a Matriz Curricular Interativa no GitHub Pages.

## Passos

### 1. Push do código para o GitHub

Certifique-se de que todos os arquivos estão commitados:

```bash
git add .
git commit -m "Reorganizar projeto para GitHub Pages"
git push origin main
```

**Arquivos importantes:**
- `index.html` — página principal
- `data/curriculo.json` e `data/curriculo.js` — dados das disciplinas
- `README.md` — documentação

### 2. Ativar GitHub Pages

1. Vá para **Settings** do repositório
2. Navegue para **Pages** (na barra lateral esquerda)
3. Em **Build and deployment**, escolha:
   - **Source**: `Deploy from a branch`
   - **Branch**: `main`
   - **Folder**: `/ (root)`
4. Clique em **Save**

### 3. Aguardar o deploy

GitHub Pages gerará o site automaticamente em alguns minutos. Você verá um link como:

```
https://deeltufop.github.io/matriz_curricular_ee/
```

> **Nota**: Leva alguns minutos para o site ficar online. Atualize a página de Settings para ver o status.

## Atualizar o site

Após fazer alterações na planilha:

1. Rode `python data_generator/extract.py` (do diretório raiz)
2. Commit dos arquivos `data/curriculo.json` e `data/curriculo.js`:

   ```bash
   git add data/
   git commit -m "Atualizar dados da matriz curricular"
   git push origin main
   ```

3. GitHub Pages atualizará automaticamente em poucos minutos

## Troubleshooting

**"Não consigo acessar a página"**
- Verifique se GitHub Pages está ativado em Settings > Pages
- Verifique o branch e a pasta configurados
- Aguarde alguns minutos; o deploy pode estar em progresso

**"Página mostra erro 404"**
- Certifique-se de que `index.html` está na raiz do repositório
- Verifique em Settings > Pages se está publicando do branch correto

**"Dados não aparecem"**
- Verifique se `data/curriculo.js` foi gerado e commitado
- Abra o navegador com DevTools (F12) e veja se há erros de console
- Confirme que `index.html` carrega `data/curriculo.js` corretamente

## URL do site

Após ativar GitHub Pages, acesse:

🔗 **https://deeltufop.github.io/matriz_curricular_ee/**

Adicione este link no README.md do repositório para facilitar o acesso dos usuários.

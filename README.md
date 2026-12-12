<p align="center">
  <img src="assets/banner.svg" alt="Matriz Curricular Interativa — Engenharia Elétrica, DEELT UFOP" width="100%">
</p>

<p align="center">
  <a href="https://deeltufop.github.io/matriz_curricular_ee/"><b>🚀 Abrir a matriz interativa</b></a>
  &nbsp;·&nbsp;
  <a href="https://docs.google.com/spreadsheets/d/1nR3TSLrDQlF4n5ghVmKSDi4-I5kvVyA_B6V9reliRBE/edit?usp=sharing">📊 Ver a planilha de dados</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/deeltufop/matriz_curricular_ee/issues">🐞 Reportar um erro</a>
</p>

---

## 🎓 O que é isso?

Sabe aquela matriz curricular em PDF, cheia de códigos, que ninguém entende de primeira?
Aqui ela virou um **mapa interativo** do curso de **Engenharia Elétrica da UFOP** (campus João Monlevade).

Clique em uma disciplina e veja na hora **o que você precisa ter cursado antes** e **o que ela libera depois**.
Ou use o simulador para marcar o que já cursou e descobrir **quanto falta para se formar**.

Funciona no computador e no celular, sem instalar nada. 📱💻

---

## 🔍 Modo Exploração — siga os fios

Escolha uma disciplina e a matriz se acende:

- 🟠 **Laranja:** os pré-requisitos, ou seja, o caminho que leva até ela.
- 🟣 **Roxo:** as disciplinas que ela desbloqueia lá na frente.
- 📄 Ao lado aparece o resumo da disciplina, a carga horária e o link da ementa.

<p align="center">
  <img src="assets/explore.png" alt="Modo Exploração: a disciplina Modelagem e Análise de Sistemas Lineares selecionada, com os pré-requisitos em laranja e as disciplinas que ela desbloqueia em roxo" width="100%">
</p>

---

## 🧮 Simulador — quanto falta?

Marque cada disciplina como **Concluída** ✔️ ou **Cursando** ▶️.
O simulador mostra:

- quantas disciplinas e horas você já cumpriu;
- quais disciplinas **já estão liberadas** para você (o selo **LIB**);
- suas escolhas de eletivas por área: **Controle**, **Sistemas Elétricos de Potência** ou **Telecomunicações**.

Fica tudo salvo no seu navegador, então você pode voltar depois e continuar de onde parou. 💾

<p align="center">
  <img src="assets/sim.png" alt="Simulador de Integralização com os três primeiros períodos concluídos, o quarto em andamento e as próximas disciplinas liberadas" width="100%">
</p>

---

## 🎨 Entendendo as cores

| Cor | Significado |
| :---: | --- |
| 🟨 | Núcleo Básico |
| 🟩 | Profissionalizante |
| 🟧 | Eletivas |
| 🟦 | Atividades: estágio, TCC, extensão e atividades complementares |

---

## 🔄 Sempre atualizada

As informações vêm direto da planilha oficial mantida pelo **Departamento de Engenharia Elétrica (DEELT)**.
Quando a coordenação muda alguma disciplina, a página já mostra a novidade em poucos minutos, sem precisar de ninguém mexer no site. ✨

📊 **Quer ver os dados crus?** A planilha é aberta para leitura: [abrir a planilha da matriz](https://docs.google.com/spreadsheets/d/1nR3TSLrDQlF4n5ghVmKSDi4-I5kvVyA_B6V9reliRBE/edit?usp=sharing).
Só a coordenação pode editar, mas qualquer pessoa pode consultar.

> **Atenção:** esta é uma ferramenta de apoio ao planejamento. Em caso de dúvida, a palavra final é sempre do **colegiado do curso** e da **matriz oficial da PROGRAD**.

---

## 🙋 Achou algo estranho?

Pré-requisito errado, nome trocado, link quebrado? Ajude a melhorar!
👉 [Abra uma issue aqui](https://github.com/deeltufop/matriz_curricular_ee/issues) ou fale com a coordenação do curso.

<details>
<summary>🛠️ Para quem vai manter o projeto</summary>

<br>

- A página é um único `index.html` publicado no **GitHub Pages**.
- Os dados são lidos da [planilha do **Google Sheets**](https://docs.google.com/spreadsheets/d/1nR3TSLrDQlF4n5ghVmKSDi4-I5kvVyA_B6V9reliRBE/edit?usp=sharing) (aba `raw`) pelo arquivo `data/sheets_loader.js`.
- Se o Google não responder, a página usa a cópia de reserva `data/curriculo.js`.
- O formato da planilha e os cuidados ao editá-la estão em [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

---

<p align="center">
  Feito com ⚡ pelo <b>Departamento de Engenharia Elétrica · DEELT/ICEA · UFOP</b><br>
  <sub>João Monlevade · Minas Gerais</sub>
</p>

![Repo Size](https://img.shields.io/github/repo-size/Domisnnet/Credit-Oracle-AI-Python?style=flat&label=REPO%20SIZE&labelColor=2d333b&color=0969da)
![Stars](https://img.shields.io/github/stars/Domisnnet/Credit-Oracle-AI-Python?style=flat&label=STARS&labelColor=2d333b&color=0969da)
![Last Commit](https://img.shields.io/github/last-commit/Domisnnet/Credit-Oracle-AI-Python?style=flat&label=LAST%20COMMIT&labelColor=2d333b&color=2ea44f)
![Version](https://img.shields.io/github/package-json/v/Domisnnet/Credit-Oracle-AI-Python?style=flat&label=VERSION&labelColor=2d333b&color=0969da&logo=python&logoColor=white)


<h2 id="sobre-o-projeto">1. 🔮 Credit Oracle - AI Python 🔗</h2>


![Status do Deploy](https://img.shields.io/badge/Status-Online-brightgreen?style=flat&logo=render&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black)
![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)
![Imagem Credit](src/assets/images/credit-oracle.png)


> Bem-vindo ao repositório Oficial do **Credit Oracle**! Este é um classificador de score de crédito com Machine Learning usando: `Python` + `Streamlit` + `Scikit Learn`, hospedado no **Render**. Ele recebe os dados de um cliente e prevê o `score_credito` em 3 classes: **Good** → **APROVADO** , **Standard** → **EM ANÁLISE** ou **Poor** → **NEGADO**.

---

<h2>📚 Tabela de Conteúdo:</h2>

| 💻 O Projeto | 🛠 Técnico | 🤝 Comunidade |
| :-----------: | :-------: | :------------: |
| [![1. Sobre](https://img.shields.io/badge/1%20-%20Sobre-4CAF50)](#sobre-o-projeto) | [![5. Destaques](https://img.shields.io/badge/5%20-%20Destaques-607D8B)](#destaques-tecnicos) | [![9. Código](https://img.shields.io/badge/9%20-%20Código-795548)](#codigo-fonte) |
| [![2. Techs](https://img.shields.io/badge/2%20-%20Techs-2196F3)](#tecnologias-utilizadas) | [![6. Como Funciona](https://img.shields.io/badge/6%20-%20Como%20Funciona-009688)](#como-funciona) | [![10. Créditos](https://img.shields.io/badge/10%20-%20Créditos-607D8B)](#creditos) |
| [![3. Acessar](https://img.shields.io/badge/3%20-%20Acessar-FF9800)](#como-acessar) | [![7. Contribuir](https://img.shields.io/badge/7%20-%20Contribuir-3F51B5)](#como-contribuir) | [![11. Licença](https://img.shields.io/badge/11%20-%20Licença-E91E63)](#licenca) |
| [![4. Funcionalidades](https://img.shields.io/badge/4%20-%20Funcionalidades-9C27B0)](#funcionalidades) | [![8. FAQ](https://img.shields.io/badge/8%20-%20FAQ-FFC107)](#faq) | [![12. Perfil](https://img.shields.io/badge/12%20-%20Perfil-212121)](#perfil-do-github) |


---


<h2 id="tecnologias-utilizadas">2. ⚙ Tecnologias Utilizadas:</h2>

| Camada | Tecnologias | Descrição |
| :----- | :---------- | :-------- |
| **Linguagem** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Linguagem principal do Projeto |
| **Front-end** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) | Interface web do Credit Oracle |
| **IA** | ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) | Modelo Random Forest que classifica o score de crédito |
| **Dados** | ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Tratamento dos Dados |
| **Modelo** | ![Joblib](https://img.shields.io/badge/Joblib-4B8BBE?style=flat-square&logo=python&logoColor=white) | Persistência do modelo treinado - `credit_model.joblib` |
| **Hosting** | ![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black) | Hospedagem da aplicação Streamlit |


---

<h2 id="como-acessar">3. 🚀 Como Acessar:</h2>

> Clique no botão abaixo para abrir o Credit Oracle online:

<div align="left">
  <a href="https://credit-oracle-ai-python.onrender.com" target="_blank">
    <img src="src/assets/images/botao.webp" height="70" alt="Botão Acessar" />
  </a>
</div>

---

<h2 id="funcionalidades">4. 🧩 Funcionalidades Principais:</h2>

<h3>As principais Funcionalidades desse Projeto:</h3>

| Funcionalidade | Descrição |
| :------------- | :-------- |
| 👤 **Simular Cliente** | Simulação individual com todos os campos de `clientes.csv` - exceto `id_cliente` e `score_credito` |
| 📁 **Novos Clientes** | Previsão em lote para `novos_clientes.csv` + download do CSV com o resultado |
| 🧠 **Treinar Modelo** | Treina o Random Forest e mostra acurácia + relatório de classificação |
| ⚖ **Decisão de Negócio** | Good = APROVADO, Standard = ANÁLISE, Poor = NEGADO + decisão de negócio |
| 📊 **Probabilidades** | Exibe a probabilidade de cada classe - Good / Standard / Poor |


---

<h2 id="destaques-tecnicos">5. 💻 Destaques Técnicos:</h2>

<h3> 🔗 Front e IA no mesmo app Streamlit:</h3>

> A interface em `src/app/frontend.py` chama o modelo Random Forest via `src/app/credit_model.py` e exibe, na mesma tela, o score previsto, as probabilidades por classe e a decisão de negócio - APROVADO / ANÁLISE / NEGADO , sem sair da aplicação.

<h3> 🔐 Segurança com .env:</h3>

> A `GOOGLE_API_KEY` é lida da Variável de Ambiente. Localmente, fica no arquivo `.env` na raiz. Em Produção, fica no `Render` em `Settings > Environment Variables` com o mesmo nome. O `.gitignore` bloqueia o `.env` de ir para o Repositório. Nunca coloque a chave direto no código.

<h3> ⚙ Deploy no Render com Python travado:</h3>

> O deploy usa Python `3.11.0` via variável de ambiente `PYTHON_VERSION` no Render, para o `pyarrow` do Streamlit instalar com wheel pronta:

```bash
PYTHON_VERSION=3.11.0
```

---

<h2 id="como-funciona">6. ⚡ Como Funciona por Dentro:</h2>

<h3>Fluxo de uma previsão de score:</h3>

| Passo | O que acontece |
| :----: | :------------- |
| **01** | Usuário preenche os dados do cliente em `frontend.py` |
| **02** | `credit_model.py` carrega o modelo treinado - `credit_model.joblib` |
| **03** | Random Forest prevê `score_credito`: Good / Standard / Poor |
| **04** | Dashboard exibe probabilidades por classe |
| **05** | Sistema traduz a classe em decisão: APROVADO / ANÁLISE / NEGADO |

> Sem Planilha. Sem Chute Manual. Sem Sair da Tela. É formulário + modelo + probabilidade + decisão.

<h3>Por que <code>Random Forest</code> e não regra fixa?</h3>

> O `Random Forest` aprende o padrão a partir de `clientes.csv`, com acurácia e relatório de classificação. Com regra fixa , cada exceção nova exigiria mudar o código à mão.

---

<h2 id="como-contribuir">7. 🤝 Como Contribuir:</h2>

> Deseja melhorar o design ou adicionar um novo recurso ❓. Siga o Fluxo Oficial:

| Fase   | Ação     | Link / Comando |
| :----: | :------- | :------------- |
| **01** | **Fork** | [![Fork](https://img.shields.io/badge/-Fazer%20Fork-blue?style=flat-square&logo=github)](https://github.com/Domisnnet/Credit-Oracle-AI-Python/fork) |
| **02** | **Branch** | `git checkout -b feature/minha-melhoria` |
| **03** | **Commit** | `git commit -m 'feat: add nova funcionalidade'` |
| **04** | **Push** | `git push origin feature/minha-melhoria` |
| **05** | **PR** | [![Abrir PR](https://img.shields.io/badge/-Abrir%20PR-green?style=flat-square&logo=git)](https://github.com/Domisnnet/Credit-Oracle-AI-Python/compare) |

<h3>🐛 Encontrou um problema ❓</h3>

> Se algo não estiver funcionando como esperado, não hesite em abrir um Chamado:

[![Issues Abertas](https://img.shields.io/github/issues/Domisnnet/Credit-Oracle-AI-Python?style=flat-square&color=red&logo=github)](https://github.com/Domisnnet/Credit-Oracle-AI-Python/issues)
[![Report Bug](https://img.shields.io/badge/Reportar-Erro-critical?style=flat-square&logo=github)](https://github.com/Domisnnet/Credit-Oracle-AI-Python/issues/new)


---

<h2 id="faq">8. 🧠 Perguntas Frequentes:</h2>

<details>
<summary><strong>Por que a primeira abertura demora? ❓</strong></summary>
<p>
  ⏳<strong>Resposta:</strong> A aplicação está no plano gratuito do Render, que dorme após um período sem uso. A primeira requisição acorda o serviço e pode levar cerca de 50 segundos. Depois disso, fica rápido.
</p>
</details>

<details>
<summary><strong>Por que o deploy falhou com erro no pyarrow? ❓</strong></summary>
<p>
  🐍<strong>Resposta:</strong> O Render pode usar um Python novo demais, sem wheel pronta para o <code>pyarrow</code>. Trave a variável <code>PYTHON_VERSION=3.11.0</code> no Render e faça <code>Clear build cache &amp; deploy</code>.
</p>
</details>

<details>
<summary><strong>Onde coloco a chave da API? ❓</strong></summary>
<p>
  🔑<strong>Resposta:</strong> No arquivo <code>.env</code> local como <code>GOOGLE_API_KEY</code> e no Render em <code>Settings &gt; Environment Variables</code> com o mesmo nome.
</p>
</details>

<details>
<summary><strong>Posso usar este projeto como base? ❓</strong></summary>
<p>
  🤝<strong>Resposta:</strong> Com certeza! O projeto é <code>Open Source</code> sob <code>Licença MIT</code>. Sinta-se livre para clonar, estudar e adaptar. Só não se esqueça de dar os devidos Créditos ao Autor Original do Projeto.
</p>
</details>


---

<h2 id="codigo-fonte">9. 💻 Código Fonte:</h2>

<h3>Conheça a Estrutura e Organização desse Projeto:</h3>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
[![Repositório](https://img.shields.io/badge/Reposit%C3%B3rio-Domisnnet%2FCredit--Oracle--AI--Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/Domisnnet/Credit-Oracle-AI-Python)


---

<h2 id="creditos">10. 📝 Créditos & Reconhecimentos:</h2>

<h3>Créditos aos Envolvidos no Projeto:</h3>

| Atribuição | Responsável / Recurso | Descrição |
| :--------- | :-------------------- | :---------- |
| **Python Dev** | **DomisDev** | Design , Frontend Streamlit , integração com o Scikit Learn e configuração do Deploy |
| **Machine Learning** | **Random Forest** | Classificação e análise de crédito |
| **Hosting** | **Render** | Hospedagem da aplicação Streamlit |


---

<h2 id="licenca">11. 📄 Licença:</h2>

Este Projeto está Licenciado sob a:  &nbsp;![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square) &nbsp; e também é: `Open Source.`


---

<h2 id="perfil-do-github">12. 👨💻 Perfil do GitHub:</h2>

<h4>Para conhecer os meus Projetos acesse o <code>Perfil Oficial</code> no <code>GitHub:</code></h4>

<a href="https://github.com/Domisnnet">
  <img src="src/assets/images/DomisDev.png" width="90" alt="Acessar perfil GitHub">
</a>

<p align="center">
  <a href="#sobre-o-projeto">
    <img src=
      "https://img.shields.io/badge/⬆️%20VOLTAR%20AO%20TOPO-26FF00?style=flat&labelColor=111827&color=0A0F1C" alt="Voltar ao topo" style="height: 30px;"
    >
  </a>
</p>

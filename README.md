# santander-dev-week-2025-etl
Projeto de ETL com Python e IA Generativa
# 🚀 Pipeline ETL com Python e IA Generativa

Este projeto é um desafio de **ETL (Extract, Transform, Load)**. Ele extrai IDs de usuários de uma planilha, utiliza IA para gerar mensagens de marketing personalizadas e carrega os dados de volta em um novo arquivo.

## 📋 Sobre o Projeto

A ideia principal é automatizar a criação de comunicação bancária personalizada. O script lê um arquivo CSV com nomes de clientes e utiliza a API da OpenAI (GPT-3.5/GPT-4) para criar frases únicas de investimento para cada perfil.

### 🛠 Tecnologias Utilizadas
* **Python 3**
* **Pandas** (Manipulação de dados/CSV)
* **OpenAI API** (Inteligência Artificial Generativa)

---

## 🔄 Adaptabilidade (Use qualquer API)

**Este código foi desenhado para ser modular.** Embora este exemplo utilize a API da OpenAI para gerar textos, a estrutura do código permite que você integre **qualquer outra API** ou fonte de dados.

Você pode facilmente substituir a função de geração de IA por:
* Outras IAs (Google Gemini, Claude, Llama).
* APIs de consulta de clima ou cotação de moedas.
* APIs internas da sua empresa.

Se você possui uma chave de API válida de outro serviço, basta alterar a função `generate_ai_news` e o pipeline continuará funcionando, entregando o resultado final organizado no CSV.

---

## ⚙️ Como Executar

### 1. Pré-requisitos
Certifique-se de ter o Python instalado e as bibliotecas necessárias:
```bash
pip install pandas openai requests

import pandas as pd
from openai import OpenAI

# --- CONFIGURAÇÕES ---
# TODO: Insira sua chave da API da OpenAI aqui
openai_api_key = 'SUA_API_KEY_DA_OPENAI_AQUI'

# Inicializa o cliente da OpenAI
client = OpenAI(api_key=openai_api_key)

# --- 1. EXTRACT (Ler dados direto do CSV) ---
print("--- 1. Iniciando Leitura do CSV ---")

try:
    # Lê o CSV garantindo que 'UserID' e 'Name' existam
    df = pd.read_csv('SDW2023.csv')
    
    # Verifica se a coluna 'Name' existe
    if 'Name' not in df.columns:
        print("Erro: O arquivo CSV precisa ter uma coluna chamada 'Name'.")
        exit()
        
    print(f"Dados carregados:\n{df.head()}")
    
except FileNotFoundError:
    print("Erro: Arquivo SDW2023.csv não encontrado.")
    exit()

# --- 2. TRANSFORM (Gerar mensagens com IA) ---
print("\n--- 2. Gerando Mensagens de Marketing (IA) ---")

def generate_ai_news(name):
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "Você é um especialista em marketing bancário."
                },
                {
                    "role": "user",
                    "content": f"Crie uma mensagem curta para {name} sobre a importância de investir dinheiro (máximo de 100 caracteres)."
                }
            ]
        )
        return completion.choices[0].message.content.strip('\"')
    except Exception as e:
        print(f"Erro na API da OpenAI: {e}")
        return "Invista seu dinheiro com segurança."

# Aplica a função para cada linha do CSV
# Criamos uma lista vazia para armazenar as mensagens
news_list = []

for index, row in df.iterrows():
    name = row['Name']
    print(f"Gerando mensagem para: {name}...")
    news = generate_ai_news(name)
    news_list.append(news)

# Adiciona a nova coluna ao DataFrame
df['Marketing_Message'] = news_list

# --- 3. LOAD (Salvar em um novo CSV) ---
print("\n--- 3. Salvando resultados ---")

output_file = 'SDW2023_RESULTADO.csv'
df.to_csv(output_file, index=False)

print(f"Sucesso! Arquivo '{output_file}' gerado com as mensagens.")
print(df)
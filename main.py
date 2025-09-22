# main.py

import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import PromptTemplate
# Importação necessária para o novo formato de chain
from langchain_core.output_parsers import StrOutputParser 

# 1. Carregar as variáveis de ambiente do arquivo .env
load_dotenv()

def criar_agente_gerador_de_testes():
    """
    Configura e retorna uma chain LCEL pronta para gerar testes unitários.
    """
    # 2. Inicializar o modelo de linguagem da Azure
    llm = AzureChatOpenAI(
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
        temperature=0.7,
        max_tokens=1000,
        # A versão da API é passada aqui na inicialização
        api_version=os.getenv("OPENAI_API_VERSION"), 
    )

    # 3. Criar o template do prompt
    prompt_template = """
    Você é um especialista em desenvolvimento de software e TDD (Test-Driven Development) em Python.
    Sua tarefa é criar testes unitários para a seguinte função Python, utilizando a biblioteca pytest.

    A saída deve ser um arquivo de código Python puro, começando com 'import pytest'.
    Não inclua nenhuma explicação, comentário ou texto adicional fora do código.
    Apenas o código do teste.

    Crie testes para os seguintes cenários:
    1.  **Casos de Sucesso:** Teste a função com entradas válidas e verifique se a saída é a esperada.
    2.  **Casos de Falha e Exceções:** Teste a função com entradas que devem gerar erros (ex: tipos de dados errados, valores inválidos como divisão por zero). Use `pytest.raises` para verificar as exceções.
    3.  **Casos Limítrofes (Edge Cases):** Teste com entradas como 0, números negativos ou outros valores que podem ser problemáticos.

    Aqui está o código da função para a qual você deve gerar os testes:
    ---
    {codigo_funcao}
    ---

    Por favor, gere o código dos testes unitários agora.
    """
    
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["codigo_funcao"]
    )
    
    # 4. Criar a "Chain" usando o novo padrão LCEL (prompt | llm | parser)
    # O StrOutputParser garante que a saída seja uma string de texto simples.
    chain = prompt | llm | StrOutputParser()
    
    return chain

def gerar_testes_para_arquivo(caminho_arquivo, agente):
    """
    Lê uma função de um arquivo, gera os testes e salva em um novo arquivo.
    """
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            codigo_funcao = f.read()

        # 5. Executar o agente com .invoke()
        # O input é um dicionário onde a chave corresponde à input_variable do prompt
        testes_gerados = agente.invoke({"codigo_funcao": codigo_funcao})

        nome_base = os.path.splitext(os.path.basename(caminho_arquivo))[0]
        caminho_saida = f"test_{nome_base}.py"

        with open(caminho_saida, 'w', encoding='utf-8') as f:
            f.write(testes_gerados)

        print(f"Testes gerados com sucesso e salvos em: {caminho_saida}")

    except FileNotFoundError:
        print(f"Erro: Arquivo não encontrado em {caminho_arquivo}")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    print("Iniciando a geração de testes unitários...")
    agente_de_testes = criar_agente_gerador_de_testes()
    gerar_testes_para_arquivo("funcoes_exemplo.py", agente_de_testes)
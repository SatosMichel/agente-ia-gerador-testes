# Agente de IA para Geração de Testes Unitários em Python

Este projeto implementa um agente de IA utilizando LangChain e Azure OpenAI para gerar automaticamente testes unitários em Python com pytest.

## Funcionalidades
- Geração automática de testes unitários para funções Python
- Utilização de LLMs via Azure OpenAI
- Prompt engineering para instruções precisas
- Ambiente configurado com python-dotenv e pytest

## Como usar
1. Configure o arquivo `.env` com suas credenciais da Azure
2. Instale as dependências com `pip install -r requirements.txt`
3. Execute o agente com `python main.py`

## Estrutura do Projeto
- `main.py`: Lógica principal do agente
- `funcoes_exemplo.py`: Funções de exemplo para teste
- `test_funcoes_exemplo.py`: Testes unitários gerados/manual
- `.env` e `.env.example`: Configuração de ambiente
- `requirements.txt`: Dependências

## Observações
- O agente utiliza o modelo GPT implantado na Azure. Certifique-se de que o nome do deployment e a versão da API estejam corretos no `.env`.

---

## ⚠️ Status Atual e Bloqueio de Cota na Azure
O código do agente de IA neste repositório está completo e funcional. Todo o processo de configuração do ambiente, instalação de dependências, desenvolvimento do prompt e depuração de erros de importação e conexão foi concluído com sucesso.

No entanto, a execução final do agente para gerar os arquivos de teste foi impedida por uma limitação de cota na plataforma Microsoft Azure, como demonstrado pela imagem abaixo.

![Erro de Cota Insuficiente na Azure](images/image_eb6b1d.png)

Este é um desafio comum ao utilizar serviços de nuvem, especialmente em contas de aprendizado ou de nível gratuito.

Para demonstrar o resultado esperado da execução bem-sucedida do agente, o arquivo `test_funcoes_exemplo.py` foi criado manualmente, contendo os testes unitários que o agente de IA deveria gerar.

---

## Conclusão da Jornada
Apesar do bloqueio na plataforma, o projeto serviu para aplicar e validar os conhecimentos em:

- Configuração de ambientes Python e gerenciamento de dependências.
- Uso da biblioteca LangChain para interagir com Modelos de Linguagem Grandes (LLMs).
- Conexão e autenticação com APIs de serviços de nuvem (Azure OpenAI).
- Engenharia de Prompt para instruir a IA a realizar tarefas específicas (geração de código pytest).
- Resolução de problemas de código e ambiente de forma iterativa.


## Autor
Michel Santos Rebouças  
Instagram: [@satosmichel_oficial](https://instagram.com/satosmichel_oficial)  
WhatsApp: (71) 98736-4775  
LinkedIn: [Michel Santos Rebouças](https://www.linkedin.com/in/michel-santos-rebou%C3%A7as-5a81b561/)

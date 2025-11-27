# Corretor Automático com ChatGPT

<p align="center">
  <img src="https://cdn.unasp.br/unasp-blog/2024/05/spongebob-study.gif" width="50%">
</p>

Um corretor ortográfico e gramatical simples que utiliza a API do OpenAI para revisar textos em português.

## Funcionalidades

- Correção automática de ortografia e gramática
- Manutenção do significado original do texto
- Interface simples via linha de comando
- Tratamento de erros de API e créditos

## Pré-requisitos

- Python 3.6+
- Conta na OpenAI com API Key com créditos

## Como baixar e usar

1. Baixe o repositório:
```bash
git clone https://github.com/seu-usuario/corretor-automatico-gpt.git
cd corretor-automatico-gpt
```

2. Instale as dependências:
```bash
pip install openai python-dotenv
```

3. Configure o arquivo `.env`:
```bash
cp .env.example .env
```
Edite o arquivo `.env` e adicione sua API Key:
```env
OPENAI_API_KEY=sua_chave_api_aqui
```

4. Execute o programa:
```bash
python main.py
```

## Estrutura do projeto

```
corretor_automatico_gpt/
├── main.py          # Código principal
├── .env            # Chave da API (não versionado)
├── .env.example    # Template de configuração
├── .gitignore      # Arquivos ignorados pelo Git
└── README.md       # Este arquivo
```

## Como usar

1. Execute o programa:
```bash
python main.py
```

2. Digite o texto que deseja revisar
3. O programa retornará a versão corrigida
4. Digite `sair` para encerrar

## Solução de problemas

- **Erro de autenticação**: Verifique se a API Key está correta no arquivo `.env`
- **Sem créditos**: Acesse https://platform.openai.com/account/billing para adicionar método de pagamento
- **Módulo não encontrado**: Execute `pip install openai python-dotenv`

## Notas

- Requer créditos na conta da OpenAI
- As correções são feitas pelo modelo GPT-3.5-turbo

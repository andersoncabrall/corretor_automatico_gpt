import openai
import os
from dotenv import load_dotenv  

load_dotenv()

openai.api_key = os.getenv('OPENAI_API_KEY')

class RevisorChatGPT:
    def revisar_texto(self, texto):
        try:
            if not openai.api_key:
                return "API Key não configurada. Verifique o arquivo .env"
            
            resposta = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system", 
                        "content": "Voce é um assistente de revisão de texto. Corrija erros de gramática, ortografia e pontuação. Mantenha o mesmo significado e estilo do texto original. Responda apenas com o texto corrigido, sem explicacoes desnecessárias."
                    },
                    {
                        "role": "user", 
                        "content": f"Corrija este texto: '{texto}'"
                    }
                ],
                temperature=0.3
            )
            
            texto_corrigido = resposta.choices[0].message.content.strip()
            return texto_corrigido
            
        except openai.error.AuthenticationError:
            return "Erro de autenticação. Verifique sua API Key no arquivo .env"
        
        except openai.error.RateLimitError:
            return "Você está sem créditos na sua API!"
        
        except openai.error.APIError as e:
            if "quota" in str(e).lower() or "billing" in str(e).lower():
                return "Você está sem créditos na sua API!"
            else:
                return f"Erro na API: {e}"
        
        except Exception as e:
            return f"Erro inesperado: {e}"

def main():
    revisor = RevisorChatGPT()
    
    print("=" * 50)
    print("REVISOR ORTOGRÁFICO COM CHATGPT")
    print("=" * 50)

    if not openai.api_key:
        print("API Key não encontrada!")
        print("Verifique o arquivo .env")
        return
    
    print("API Key configurada com sucesso!")
    print("Digite seu texto para revisão ou 'sair' para encerrar")
    print()
    
    while True:
        texto = input("Seu texto: ").strip()
        
        if texto.lower() == 'sair':
            print("Até mais!")
            break
        
        if not texto:
            print("Digite algum texto")
            continue
        
        print("Revisando...")
        
        texto_corrigido = revisor.revisar_texto(texto)
        
        print(f"{texto_corrigido}")
        print("-" * 50)

if __name__ == "__main__":
    main()
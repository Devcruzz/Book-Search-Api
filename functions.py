import requests

# Função que pegar todos os dados vindo da api
def get_Books_From_Api(nameBook, maxResults):
    try:
        url_base = "https://www.googleapis.com/books/v1/volumes?q="
        modify_url = f"{url_base}{nameBook}&printType=books&maxResults={maxResults}"
        
        response = requests.get(modify_url)

      #TRATAMENTO DE ERROS
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 401:
            return {"erro": "API Key inválida ou não fornecida."}
        elif response.status_code == 404:
            return {"erro": "Página não encontrada."}
        elif response.status_code == 429:
            return {"erro": "Muitas requisições. Tente novamente mais tarde."}
        else:
            return {"erro": f"Erro inesperado: {response.status_code}"}
        
    except requests.exceptions.Timeout:
        return {"erro": "A requisição demorou muito (timeout)."}
    except requests.exceptions.ConnectionError:
        return {"erro": "Falha de conexão. Verifique sua internet."}
    except Exception as e:
        return {"erro": f"Ocorreu um erro: {e}"}
    
# Função que filtra apenas os campos necessários para visualização do user
def get_books_filter(nameBook, maxResults):
    book_data = get_Books_From_Api(nameBook, maxResults)
    
    #Nó para formatação de cada item recebido da consulta
    for items in book_data.get("items"):
        volume_info = items.get("volumeInfo")
        result_filter_content = {
            "título": volume_info.get("title"),
            "SubTitulo": volume_info.get("subtitle"),
            "autor": volume_info.get("authors"),
            "data_publicacao": volume_info.get("publishedDate"),
            "descrição": volume_info.get("description") 
        }
           
    # Nó para exibição de todos os resultados
    for key, value in result_filter_content.items():
        print(f"{key}: {value}")
    print("-" * 50 + "\n")
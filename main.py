from functions import get_books_filter

if __name__ == "__main__":
    nameBook = input("Qual o livro você gostaria pesquisar ?\n==> ")
    maxResults = input("QUer receber quantos resultados de possiveis livros ?\n==> ")
    
    get_books_filter(nameBook, maxResults)
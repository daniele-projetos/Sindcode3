from django.shortcuts import render
from django.db.models import Q  # Importação necessária para buscas em múltiplos campos (OR)

from noticias.models import Categoria, Autor, Noticia


# Função para listar categorias (mantida)
def categorias(request):
    # return HttpResponse("<h1>Alô Django 2005</h1>")
    # definindo um mock com dict (dicionário python)
    # dados ={
    #     1:{"titulo":"mulheres dev","conteudo":"mulheres programadores em python","data_publicacao":"29/10/2025"},
    #     2:{"titulo":"programadores kids","conteudo":"programadores em python no dia das crianças","data_publicacao":"12/10/2025"},
    #     3:{"titulo":"Josias novo presidente","conteudo":"Josias é nosso novo presidente","data_publicacao":"06/06/2006"},
    # }
    categorias = Categoria.objects.all()
    return render(request, 'noticias/index.html', {'cards': categorias})


# Função para listar autores (mantida)
def autores(request):
    autores = Autor.objects.all()
    return render(request, 'noticias/nossos-autores.html', {'autores': autores})


# Função para listar todas as notícias na página inicial (mantida)
def index(request):
    noticias = Noticia.objects.all()
    return render(request, 'noticias/index.html', {'noticias': noticias})


# Função de Busca (NOVA)
def busca_resultado(request):
    """
    Processa o termo de busca ('q') enviado via GET e retorna as notícias filtradas.
    """
    # Pega o termo de busca do campo 'q' do formulário (método GET)
    query = request.GET.get('q')

    # Define o template que será usado para exibir os resultados (usando o index.html)
    template_name = 'noticias/busca.html'

    if query:
        # Realiza a busca utilizando Q para buscar em múltiplos campos (titulo E conteudo)
        # __icontains: busca insensível a maiúsculas/minúsculas e verifica se o termo está contido.
        resultados = Noticia.objects.filter(
            Q(titulo__icontains=query) |
            Q(conteudo__icontains=query)
        ).distinct()

        # O contexto passa a lista filtrada de resultados
        contexto = {
            'noticias': resultados,
            'query': query  # Passa o termo de busca para ser exibido no template
        }
    else:
        # Se não houver termo de busca, exibe todas as notícias (comportamento padrão, pode ser ajustado)
        resultados = Noticia.objects.all()
        contexto = {'noticias': resultados}

    return render(request, template_name, contexto)
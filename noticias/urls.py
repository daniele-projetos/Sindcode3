from django.urls import path
from noticias.views import index, autores, busca_resultado  # ✅ Importe a nova função de busca

urlpatterns = [
    # Rota da página inicial
    path('', index, name='index'),

    # Rota dos autores
    path('autor/', autores, name='autores'),

    # ✅ NOVO: Rota para a Busca
    # Este 'name' deve ser o mesmo usado no action do formulário: {% url 'busca_geral' %}
    path('buscar/', busca_resultado, name='busca_geral'),
]
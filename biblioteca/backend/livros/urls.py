from django.urls import path

from . import views

urlpatterns = [
    path("livros/", views.livro_lista),
    path("livros/<int:pk>/", views.livro_detalhe),
]

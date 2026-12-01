from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Livro
from .serializers import LivroSerializer

NAO_ENCONTRADO = {"detail": "Livro não encontrado."}


@api_view(["GET", "POST"])
def livro_lista(request):
    if request.method == "GET":
        serializer = LivroSerializer(Livro.objects.all().order_by("id"), many=True)
        return Response(serializer.data)

    serializer = LivroSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)  # 400 com os erros
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def livro_detalhe(request, pk):
    try:
        livro = Livro.objects.get(pk=pk)
    except Livro.DoesNotExist:
        return Response(NAO_ENCONTRADO, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        return Response(LivroSerializer(livro).data)

    if request.method == "DELETE":
        livro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    # PUT exige todos os campos; PATCH aceita só os que mudaram
    serializer = LivroSerializer(
        livro, data=request.data, partial=(request.method == "PATCH")
    )
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)

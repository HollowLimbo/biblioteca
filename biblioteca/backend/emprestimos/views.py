from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Emprestimo
from .serializers import EmprestimoSerializer


class EmprestimoViewSet(ModelViewSet):
    queryset = Emprestimo.objects.select_related("leitor", "livro").order_by("id")
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action == "list":  # filtro ?status=
            status_param = self.request.query_params.get("status")
            if status_param:
                qs = qs.filter(status=status_param.upper())  # aceita minúsculas
        return qs

    @action(detail=False, methods=["get"])
    def ativos(self, request):  # GET /api/emprestimos/ativos/
        qs = self.get_queryset().filter(status="EMPRESTADO")
        return Response(self.get_serializer(qs, many=True).data)

from rest_framework import serializers

from .models import Emprestimo


class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source="leitor.nome", read_only=True)
    livro_titulo = serializers.CharField(source="livro.titulo", read_only=True)

    class Meta:
        model = Emprestimo
        fields = [
            "id",
            "data_emprestimo",
            "data_devolucao",
            "status",
            "leitor",
            "leitor_nome",
            "livro",
            "livro_titulo",
        ]

    def validate(self, attrs):
        # No PATCH parcial, usa a data já salva quando só uma das duas é enviada
        inst = self.instance
        emprestimo = attrs.get(
            "data_emprestimo", inst.data_emprestimo if inst else None
        )
        devolucao = attrs.get(
            "data_devolucao", inst.data_devolucao if inst else None
        )
        if emprestimo and devolucao and devolucao <= emprestimo:
            raise serializers.ValidationError(
                "A data de devolução precisa ser depois da data do empréstimo."
            )
        return attrs

from rest_framework import serializers

from .models import Livro


class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = "__all__"

    def validate_ano_publicacao(self, value):
        if value < 1450 or value > 2026:
            raise serializers.ValidationError("Ano de publicação inválido.")
        return value

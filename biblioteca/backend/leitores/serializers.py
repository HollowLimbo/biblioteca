from rest_framework import serializers

from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitor
        fields = ["id", "nome", "email", "senha", "data_cadastro"]
        read_only_fields = ["data_cadastro"]
        # a senha entra no POST/PUT, mas nunca aparece na resposta
        extra_kwargs = {"senha": {"write_only": True}}

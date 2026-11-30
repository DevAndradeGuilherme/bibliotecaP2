from rest_framework import serializers
from .models import Emprestimo

class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source='leitor.nome', read_only=True)
    livro_titulo = serializers.CharField(source='livro.titulo', read_only=True)

    class Meta:
        model = Emprestimo
        fields = [
            'id', 'data_emprestimo', 'data_devolucao', 'status',
            'leitor', 'leitor_nome', 'livro', 'livro_titulo',
        ]
    def validate_data(self, data_devolucao, data_emprestimo):
        if data_devolucao > data_emprestimo:
            raise serializers.ValidationError('A data de emprestimo precisa ser menor que a data de devolução.')
        return data_devolucao
from rest_framework import serializers
from cursos.models import Curso, Avaliacao

from django.db.models import Avg # aula 30

class AvaliacaoSerializer(serializers.ModelSerializer):

    
    class Meta:
        # nao aparece no get
        extra_kwargs = {
            'email' : {'write_only':True}
        }

        model = Avaliacao

        fields = [
            'id',
            'curso',
            'nome',
            'email',
            'comentario',
            'nota',
            'criacao',
            'ativo',
            
        ]

    # Aula 29
    def validate_nota(self, valor):
        if valor in range(1,6):
            return valor 

        raise serializers.ValidationError('Avaliação deve estar entre 1 e 5.')


class CursoSerializer(serializers.ModelSerializer):

    # All fields are showed
    avaliacoes = AvaliacaoSerializer(many=True, read_only=True)

    # HyperLinked Related Field
    # avaliacoes = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name="avaliacao-detail")

    # Only the primary key is showed
    #
    #avaliacoes = serializers.PrimaryKeyRelatedField(
    #    many=True, read_only=True
    #)

    media_avaliacoes = serializers.SerializerMethodField() # step1. aula 30                   
    class Meta:
        model = Curso 
        fields = [
            'id',
            'titulo',
            'url',
            'criacao',
            'ativo', 
            'avaliacoes',
            'media_avaliacoes', # step2. aula 30
        ]

    # step3. aula 30
    def get_media_avaliacoes(self, obj):

        # related_name='avaliacoes'
        media = obj.avaliacoes.aggregate(Avg('nota')).get('nota__avg')

        if media is None:
            return 0
        
        return round( media * 2) / 2 
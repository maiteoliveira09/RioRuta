from rest_framework import serializers
from .models import Clasificacion

class ClasificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clasificacion
        fields = ["id", "tipo", "confianza", "origen", "creado"]
        read_only_fields = ["id", "creado"]

    def validate_confianza(self, valor):
        if not 0 <= valor <= 1:
            raise serializers.ValidationError(
                "La confianza debe estar entre 0 y 1."
            )
        return valor

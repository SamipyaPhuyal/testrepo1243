from rest_framework.serializers import ModelSerializer
from .models import Apple
class FruitSerializer(ModelSerializer):
    class Meta:
        model=Apple
        fields="__all__"
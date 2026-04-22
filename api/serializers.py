from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Categoria, Prodotto, Ordine, OrdineProdotto


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ProdottoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prodotto
        fields = '__all__'


class OrdineProdottoSerializer(serializers.ModelSerializer):
    prodotto_id = serializers.IntegerField()

    class Meta:
        model = OrdineProdotto
        fields = ['prodotto_id', 'quantita']


class OrdineSerializer(serializers.ModelSerializer):
    prodotti = OrdineProdottoSerializer(many=True, read_only=True)

    class Meta:
        model = Ordine
        fields = ['id', 'utente', 'data_ordine', 'stato', 'totale', 'note', 'prodotti']
        read_only_fields = ['utente', 'totale', 'data_ordine', 'stato']


class CreaOrdineSerializer(serializers.Serializer):
    note = serializers.CharField(required=False, allow_blank=True)
    prodotti = OrdineProdottoSerializer(many=True)

    def validate_prodotti(self, value):
        if not value:
            raise serializers.ValidationError("L'ordine deve avere almeno un prodotto.")
        return value


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_staff']
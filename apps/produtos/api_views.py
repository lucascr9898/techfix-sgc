from rest_framework import serializers, generics, permissions
from .models import Produto


class ProdutoSerializer(serializers.ModelSerializer):
    estoque_baixo = serializers.BooleanField(read_only=True)

    class Meta:
        model = Produto
        fields = '__all__'

    def validate_preco(self, value):
        if value < 0:
            raise serializers.ValidationError('Preço não pode ser negativo.')
        return value


class ProdutoListCreateAPI(generics.ListCreateAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.request.query_params.get('q', '')
        qs = Produto.objects.all()
        if q:
            from django.db.models import Q
            qs = qs.filter(Q(nome__icontains=q))
        return qs


class ProdutoDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [permissions.IsAuthenticated]

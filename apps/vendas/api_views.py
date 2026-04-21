from rest_framework import serializers, generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import transaction
from .models import Venda, ItemVenda
from apps.clientes.models import Cliente
from apps.produtos.models import Produto


class ItemVendaSerializer(serializers.ModelSerializer):
    produto_nome = serializers.CharField(source='produto.nome', read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = ItemVenda
        fields = ['id', 'produto', 'produto_nome', 'quantidade', 'preco_unitario', 'subtotal']

    def get_subtotal(self, obj):
        return obj.subtotal()


class VendaSerializer(serializers.ModelSerializer):
    itens = ItemVendaSerializer(many=True, read_only=True)
    cliente_nome = serializers.CharField(source='cliente.nome', read_only=True)
    usuario_nome = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        model = Venda
        fields = ['id', 'data', 'cliente', 'cliente_nome', 'usuario', 'usuario_nome', 'valor_total', 'status', 'observacoes', 'itens']


class VendaListAPI(generics.ListAPIView):
    queryset = Venda.objects.select_related('cliente', 'usuario').prefetch_related('itens__produto')
    serializer_class = VendaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        cliente_id = self.request.query_params.get('cliente_id')
        data_inicio = self.request.query_params.get('data_inicio')
        data_fim = self.request.query_params.get('data_fim')
        if cliente_id:
            qs = qs.filter(cliente_id=cliente_id)
        if data_inicio:
            qs = qs.filter(data__date__gte=data_inicio)
        if data_fim:
            qs = qs.filter(data__date__lte=data_fim)
        return qs


class VendaDetailAPI(generics.RetrieveAPIView):
    queryset = Venda.objects.select_related('cliente', 'usuario').prefetch_related('itens__produto')
    serializer_class = VendaSerializer
    permission_classes = [permissions.IsAuthenticated]


class VendaCreateAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        cliente_id = request.data.get('cliente_id')
        itens = request.data.get('itens', [])
        observacoes = request.data.get('observacoes', '')

        if not itens:
            return Response({'erro': 'A venda deve ter pelo menos um item.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            cliente = Cliente.objects.get(pk=cliente_id)
        except Cliente.DoesNotExist:
            return Response({'erro': 'Cliente não encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        with transaction.atomic():
            venda = Venda.objects.create(cliente=cliente, usuario=request.user, observacoes=observacoes)
            for item in itens:
                try:
                    produto = Produto.objects.get(pk=item['produto_id'])
                except Produto.DoesNotExist:
                    return Response({'erro': f"Produto {item['produto_id']} não encontrado."}, status=status.HTTP_404_NOT_FOUND)
                quantidade = int(item['quantidade'])
                if not produto.disponivel(quantidade):
                    return Response({'erro': f'Estoque insuficiente para {produto.nome}.'}, status=status.HTTP_400_BAD_REQUEST)
                ItemVenda.objects.create(venda=venda, produto=produto, quantidade=quantidade, preco_unitario=produto.preco)
                produto.quantidade_estoque -= quantidade
                produto.save()
            venda.calcular_total()

        return Response(VendaSerializer(venda).data, status=status.HTTP_201_CREATED)

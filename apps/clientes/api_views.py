from rest_framework import serializers, generics, permissions
from .models import Cliente
import re


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

    def validate_cpf(self, value):
        cpf = re.sub(r'\D', '', value)
        if len(cpf) != 11:
            raise serializers.ValidationError('CPF deve ter 11 dígitos.')
        return cpf

    def validate_email(self, value):
        if '@' not in value:
            raise serializers.ValidationError('Email inválido.')
        return value


class ClienteListCreateAPI(generics.ListCreateAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.request.query_params.get('q', '')
        qs = Cliente.objects.all()
        if q:
            from django.db.models import Q
            qs = qs.filter(Q(nome__icontains=q) | Q(cpf__icontains=q))
        return qs


class ClienteDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def destroy(self, request, *args, **kwargs):
        from rest_framework.response import Response
        from rest_framework import status
        cliente = self.get_object()
        if not cliente.pode_ser_removido():
            return Response({'erro': 'Cliente possui vendas e não pode ser removido.'}, status=status.HTTP_400_BAD_REQUEST)
        return super().destroy(request, *args, **kwargs)

from rest_framework import viewsets
from .models import Pessoas
from .serializers import PessoasSerializer

class PessoasViewSet(viewsets.ModelViewSet):
    queryset = Pessoas.objects.all().order_by('id')
    serializer_class = PessoasSerializer
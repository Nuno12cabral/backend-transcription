from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def mensagem(request):
    return Response({"mensagem": "Olá do backend Django!"})

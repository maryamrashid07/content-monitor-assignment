from rest_framework import viewsets, views, status
from rest_framework.response import Response
from .models import Keyword, Flag
from .serializers import KeywordSerializer, FlagSerializer
from .services import run_content_scan

class KeywordViewSet(viewsets.ModelViewSet):
    """Handles POST /keywords/ (and GET, etc.) """
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer

class FlagViewSet(viewsets.ModelViewSet):
    """Handles GET /flags/ and PATCH /flags/{id}/ """
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer
    http_method_names = ['get', 'patch'] # Restrict methods based on requirements

class ScanAPIView(views.APIView):
    """Handles POST /scan/ """
    def post(self, request):
        result = run_content_scan()
        return Response(result, status=status.HTTP_200_OK)
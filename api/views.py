from rest_framework import generics, permissions, response
from rest_framework.views import APIView
from .models import Item
from .serializers import ItemSerializer, UserSerializer

class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        data = UserSerializer(request.user).data
        return response.Response(data)

class ItemListCreateView(generics.ListCreateAPIView):
    queryset = Item.objects.select_related("created_by").all()
    serializer_class = ItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class AdminStatsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return response.Response({
            "message": "Welcome, admin!",
            "total_items": Item.objects.count(),
            "total_users": request.user.__class__.objects.count(),
        })

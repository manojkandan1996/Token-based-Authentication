from django.urls import path
from .views import MeView, ItemListCreateView, AdminStatsView

urlpatterns = [
    path("me/", MeView.as_view(), name="me"),
    path("items/", ItemListCreateView.as_view(), name="items"),
    path("admin-stats/", AdminStatsView.as_view(), name="admin-stats"),
]

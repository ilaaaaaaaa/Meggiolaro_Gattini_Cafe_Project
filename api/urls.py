from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    RegisterView, MeView,
    CategoriaListView, CategoriaDetailView,
    ProdottoListView, ProdottoDetailView,
    OrdineListView, OrdineDetailView, OrdineStatoView
)

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/me/', MeView.as_view(), name='me'),

    # Categorie
    path('categorie/', CategoriaListView.as_view(), name='categorie-list'),
    path('categorie/<int:pk>/', CategoriaDetailView.as_view(), name='categorie-detail'),

    # Prodotti
    path('prodotti/', ProdottoListView.as_view(), name='prodotti-list'),
    path('prodotti/<int:pk>/', ProdottoDetailView.as_view(), name='prodotti-detail'),

    # Ordini
    path('ordini/', OrdineListView.as_view(), name='ordini-list'),
    path('ordini/<int:pk>/', OrdineDetailView.as_view(), name='ordini-detail'),
    path('ordini/<int:pk>/stato/', OrdineStatoView.as_view(), name='ordini-stato'),
]
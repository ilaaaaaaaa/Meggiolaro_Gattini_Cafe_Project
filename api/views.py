from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User

from .models import Categoria, Prodotto, Ordine, OrdineProdotto
from .serializers import (
    CategoriaSerializer, ProdottoSerializer,
    OrdineSerializer, CreaOrdineSerializer,
    RegisterSerializer, UserSerializer
)
from .permissions import IsAdminOrReadOnly, IsOwnerOrAdmin

# --- AUTH ---

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


# --- CATEGORIE ---

class CategoriaListView(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminOrReadOnly]


class CategoriaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminOrReadOnly]


# --- PRODOTTI ---

class ProdottoListView(generics.ListCreateAPIView):
    serializer_class = ProdottoSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = Prodotto.objects.all()
        categoria = self.request.query_params.get('categoria')
        disponibile = self.request.query_params.get('disponibile')
        search = self.request.query_params.get('search')

        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        if disponibile == 'true':
            queryset = queryset.filter(disponibile=1)
        if search:
            queryset = queryset.filter(nome__icontains=search) | \
                       queryset.filter(descrizione__icontains=search)
        return queryset


class ProdottoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Prodotto.objects.all()
    serializer_class = ProdottoSerializer
    permission_classes = [IsAdminOrReadOnly]


# --- ORDINI ---

class OrdineListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.is_staff:
            ordini = Ordine.objects.all()
        else:
            ordini = Ordine.objects.filter(utente=request.user)
        serializer = OrdineSerializer(ordini, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CreaOrdineSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        prodotti_data = serializer.validated_data['prodotti']
        note = serializer.validated_data.get('note', '')

        # Calcola il totale
        totale = 0
        for item in prodotti_data:
            try:
                prodotto = Prodotto.objects.get(id=item['prodotto_id'])
                totale += prodotto.prezzo * item['quantita']
            except Prodotto.DoesNotExist:
                return Response(
                    {'error': f"Prodotto {item['prodotto_id']} non trovato."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Crea l'ordine
        ordine = Ordine.objects.create(
            utente=request.user,
            note=note,
            totale=totale
        )

        # Crea le righe ordine_prodotto
        for item in prodotti_data:
            prodotto = Prodotto.objects.get(id=item['prodotto_id'])
            OrdineProdotto.objects.create(
                ordine=ordine,
                prodotto=prodotto,
                quantita=item['quantita']
            )

        return Response(OrdineSerializer(ordine).data, status=status.HTTP_201_CREATED)


class OrdineDetailView(generics.RetrieveAPIView):
    serializer_class = OrdineSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Ordine.objects.all()
        return Ordine.objects.filter(utente=self.request.user)


class OrdineStatoView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        if not request.user.is_staff:
            return Response(
                {'error': 'Solo gli admin possono aggiornare lo stato.'},
                status=status.HTTP_403_FORBIDDEN
            )
        try:
            ordine = Ordine.objects.get(pk=pk)
        except Ordine.DoesNotExist:
            return Response({'error': 'Ordine non trovato.'}, status=status.HTTP_404_NOT_FOUND)

        nuovo_stato = request.data.get('stato')
        stati_validi = ['in_attesa', 'in_preparazione', 'completato', 'annullato']
        if nuovo_stato not in stati_validi:
            return Response({'error': 'Stato non valido.'}, status=status.HTTP_400_BAD_REQUEST)

        ordine.stato = nuovo_stato
        ordine.save()
        return Response(OrdineSerializer(ordine).data)
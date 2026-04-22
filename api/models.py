from django.db import models
from django.contrib.auth.models import User


class Categoria(models.Model):
    nome = models.TextField()
    descrizione = models.TextField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'categoria'

    def __str__(self):
        return self.nome


class Prodotto(models.Model):
    nome = models.TextField()
    descrizione = models.TextField(null=True, blank=True)
    prezzo = models.FloatField()
    disponibile = models.IntegerField(default=1)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, null=True, blank=True
    )
    immagine_url = models.TextField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'prodotto'

    def __str__(self):
        return self.nome


class Ordine(models.Model):
    STATI = [
        ('in_attesa', 'In attesa'),
        ('in_preparazione', 'In preparazione'),
        ('completato', 'Completato'),
        ('annullato', 'Annullato'),
    ]
    utente = models.ForeignKey(User, on_delete=models.CASCADE)
    data_ordine = models.DateTimeField(auto_now_add=True)
    stato = models.TextField(default='in_attesa', choices=STATI)
    totale = models.FloatField(default=0.0)
    note = models.TextField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'ordine'

    def __str__(self):
        return f'Ordine #{self.id} - {self.utente}'


class OrdineProdotto(models.Model):
    ordine = models.ForeignKey(
        Ordine, on_delete=models.CASCADE, related_name='prodotti'
    )
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE)
    quantita = models.IntegerField(default=1)

    class Meta:
        managed = False
        db_table = 'ordine_prodotto'
from django import forms
from .models import Livre, Emprunt


class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'date_publication', 'disponible']
        widgets = {
            'date_publication': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }


class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['nom_emprunteur']

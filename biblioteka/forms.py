from datetime import date, date

from django import forms

from .models import Autor, Czytelnik, Ksiazka

class KsiazkaForm(forms.ModelForm):
    class Meta:
        model = Ksiazka
        fields = ["tytul", "autor", "rok", "dostepna"]
        labels = {"tytul": "Tytuł", "autor": "Autor", "rok": "Rok wydania", "dostepna": "Dostępna"}

    def clean_rok(self):
        rok = self.cleaned_data["rok"]
        if rok > date.today().year:
            raise forms.ValidationError("Rok wydania nie może być w przyszłości.")
        return rok

    class CzytelnikForm(forms.ModelForm):
        class Meta:
            model = Czytelnik
            fields = ["imie", "email"]
            labels = {"imie": "Imię", "email": "Adres e-mail"}
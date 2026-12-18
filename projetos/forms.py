from django import forms

from .models import Integrante, Projeto

from django.forms import inlineformset_factory


class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]

    def clean_Titulo(self):
        titulo = self.cleaned_data["titulo"]
        return titulo.strip()

IntegranteFormSet = inlineformset_factory(Projeto, Integrante, fields=("nome", "matricula"), extra=2, min_num=1,
 validate_min=True, can_delete=True,)



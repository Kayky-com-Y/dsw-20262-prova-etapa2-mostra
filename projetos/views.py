from django.shortcuts import get_object_or_404, render

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse

from .mixins import IntegranteFormSetMixin, AuthorRequiredMixin
from .forms import ProjetoForm


from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Projeto

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/Projeto_detail.html"
    context_object_name = "projeto"


class ProjetoCreateView(LoginRequiredMixin, IntegranteFormSetMixin, CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/Projeto_form.html"

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("detalhe", kwargs={"pk": self.object.pk})


class ProjetoUpdateView(LoginRequiredMixin, AuthorRequiredMixin, IntegranteFormSetMixin, UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/Projeto_form.html"
    success_url = reverse_lazy("projetos:index")


class ProjetoDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Projeto
    template_name = "projetos/Projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")

class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"
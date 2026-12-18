from django.shortcuts import redirect
from django.db import transaction


from .forms import IntegranteFormSet


from django.contrib.auth.mixins import UserPassesTestMixin

class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.get_object().autor == self.request.user

    def handle_no_permission(self):
        return redirect("projetos:index") 

class IntegranteFormSetMixin:
    def get_formset(self):
        if self.request.method == "POST":
            return IntegranteFormSet(self.request.POST, instance=self.object)
        return IntegranteFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "formset" not in context:
            context["formset"] = self.get_formset()
        return context

    def form_valid(self, form):
        formset = self.get_formset()

        if not formset.is_valid():
            return self.render_to_response(
                self.get_context_data(form=form, formset=formset)
            )

        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()

        return redirect(self.get_success_url())
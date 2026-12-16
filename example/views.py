from django import forms
from django.views.generic import FormView

from clearable_widget import ClearableInput


class TestForm(forms.Form):
    field = forms.CharField(
        label="Input",
        widget=ClearableInput(
            attrs={
                # Tailwind classes. A fixed width, not w-full: the widget's holder
                # is inline-block and sizes itself to the input.
                "class": (
                    "w-80 rounded-lg border border-slate-300 px-3 py-2 text-sm"
                    " shadow-sm focus:border-indigo-500 focus:outline-none focus:ring-2"
                    " focus:ring-indigo-500/20"
                ),
            },
        ),
        initial="Clear me",
    )


class TestView(FormView):
    form_class = TestForm

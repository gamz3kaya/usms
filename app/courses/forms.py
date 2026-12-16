from decimal import Decimal

from django import forms
from django.db import transaction

from .models import Grade


class GradesForm(forms.Form):
    """One grade field for every student enrolled in a course."""

    def __init__(self, enrollments, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.enrollments = {f'grade_{e.pk}': e for e in enrollments}
        choices = [('', 'Not graded')] + [(str(v), str(v)) for v in Grade.SCALE]
        for name, enrollment in self.enrollments.items():
            grade = getattr(enrollment, 'grade', None)
            self.fields[name] = forms.TypedChoiceField(
                label=str(enrollment.student), choices=choices, coerce=Decimal,
                empty_value=None, required=False, initial=grade and str(grade.value),
                error_messages={'invalid_choice': 'Choose a grade from the scale 2.0 - 5.0.'})

    def rows(self):
        return [(enrollment, self[name]) for name, enrollment in self.enrollments.items()]

    @transaction.atomic
    def save(self):
        for name in self.changed_data:
            if name not in self.data:
                continue  # e.g. enrolled after the page was opened: leave untouched
            value = self.cleaned_data[name]
            if value is None:
                Grade.objects.filter(enrollment=self.enrollments[name]).delete()
            else:
                Grade.objects.update_or_create(
                    enrollment=self.enrollments[name], defaults={'value': value})

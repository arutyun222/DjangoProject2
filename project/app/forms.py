from django import forms

class LanguageForm(forms.Form):
    LANGUAGE_CHOICES = [
        ('Python', 'Python'),
        ('JavaScript', 'JavaScript'),
        ('Java', 'Java'),
        ('C++', 'C++'),
        ('Ruby', 'Ruby'),
    ]
    
    choice = forms.ChoiceField(
        choices=LANGUAGE_CHOICES,
        widget=forms.RadioSelect,
        label='Какой язык программирования вам нравится?'
    )
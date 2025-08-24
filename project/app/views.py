from django.shortcuts import render, redirect
from .forms import LanguageForm

def poll_view(request):
    if request.method == 'POST':
        form = LanguageForm(request.POST)
        if form.is_valid():
            choice = form.cleaned_data['choice']
            return redirect('result', choice=choice)
    else:
        form = LanguageForm()
    
    return render(request, 'simple_poll/poll_form.html', {'form': form})

def result_view(request, choice):
    return render(request, 'simple_poll/result.html', {'choice': choice})
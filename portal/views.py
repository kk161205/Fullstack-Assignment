from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .forms import ExamFormEntry
from .models import ExamForm

@login_required
def dashboard(request):
    return render(request, 'portal/dashboard.html')

@login_required
def fill_exam_form(request):
    if request.method == 'POST':
        form = ExamFormEntry(request.POST)
        if form.is_valid():
            exam_entry = form.save(commit=False)
            exam_entry.student = request.user
            exam_entry.save()
            return render(request, 'portal/success.html')
    else:
        form = ExamFormEntry()
    
    return render(request, 'portal/exam_form.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

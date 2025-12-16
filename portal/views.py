from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Opportunity, University
from .forms import OpportunityForm

def home(request):
    recent_opportunities = Opportunity.objects.all().order_by('-created_at')[:5]
    return render(request, 'portal/home.html', {'recent_opportunities': recent_opportunities})

def opportunity_list(request):
    opportunities = Opportunity.objects.all().order_by('-created_at')
    return render(request, 'portal/opportunity_list.html', {'opportunities': opportunities})

@login_required
def post_opportunity(request):
    if request.method == 'POST':
        form = OpportunityForm(request.POST)
        if form.is_valid():
            opportunity = form.save(commit=False)
            opportunity.posted_by = request.user
            opportunity.save()
            return redirect('opportunity_list')
    else:
        form = OpportunityForm()
    return render(request, 'portal/post_opportunity.html', {'form': form})

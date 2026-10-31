from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Lab, LabProgress


def lab_list_view(request):
    labs = Lab.objects.filter(is_published=True).order_by('sort_order')

    completed_lab_ids = set()
    if request.user.is_authenticated:
        completed_lab_ids = set(
            LabProgress.objects.filter(user=request.user, completed=True).values_list('lab_id', flat=True)
        )

    return render(request, 'labs/lab_list.html', {
        'labs': labs,
        'completed_lab_ids': completed_lab_ids,
    })


def lab_detail_view(request, slug):
    lab = get_object_or_404(Lab, slug=slug, is_published=True)

    user_progress = None
    if request.user.is_authenticated:
        user_progress = LabProgress.objects.filter(user=request.user, lab=lab).first()

    return render(request, f'labs/{lab.slug}.html', {
        'lab': lab,
        'user_progress': user_progress,
        'is_completed': user_progress.completed if user_progress else False,
    })


@login_required
def complete_lab_view(request, slug):
    lab = get_object_or_404(Lab, slug=slug, is_published=True)

    progress, created = LabProgress.objects.get_or_create(user=request.user, lab=lab)
    progress.completed = True
    progress.score = 100
    progress.completed_at = timezone.now()
    progress.save()

    messages.success(request, f'Congratulations! You have completed the {lab.title}.')
    return redirect('lab_detail', slug=slug)

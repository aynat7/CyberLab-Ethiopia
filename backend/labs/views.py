from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from .models import Lab, LabTask, LabProgress


def lab_list_view(request):
    """
    Lab Catalog: Displays all published cybersecurity labs grouped by categories,
    with multi-faceted filtering (category, difficulty, completion status, search).
    """
    category_filter = request.GET.get('category', '').strip()
    difficulty_filter = request.GET.get('difficulty', '').strip()
    status_filter = request.GET.get('status', '').strip()
    search_query = request.GET.get('q', '').strip()

    labs = Lab.objects.filter(is_published=True).prefetch_related('tasks')

    if category_filter:
        labs = labs.filter(category=category_filter)
    if difficulty_filter:
        labs = labs.filter(difficulty=difficulty_filter)
    if search_query:
        labs = labs.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__icontains=search_query)
        )

    completed_lab_ids = set()
    in_progress_lab_ids = set()
    user_scores = {}
    total_points_earned = 0

    if request.user.is_authenticated:
        progress_qs = LabProgress.objects.filter(user=request.user)
        for p in progress_qs:
            user_scores[p.lab_id] = p.score
            if p.completed:
                completed_lab_ids.add(p.lab_id)
                total_points_earned += p.score
            else:
                in_progress_lab_ids.add(p.lab_id)

        if status_filter == 'completed':
            labs = labs.filter(id__in=completed_lab_ids)
        elif status_filter == 'in_progress':
            labs = labs.filter(id__in=in_progress_lab_ids)
        elif status_filter == 'not_started':
            started_ids = completed_lab_ids.union(in_progress_lab_ids)
            labs = labs.exclude(id__in=started_ids)

    # Categories list with counts
    all_categories = [
        'SQL Injection Awareness',
        'Cross-Site Scripting (XSS)',
        'Authentication Security',
        'IDOR and Access Control',
        'HTTP Security Headers',
        'Password Security',
        'Network Security Fundamentals',
        'Linux Security'
    ]

    # Annotate labs with user status
    labs_data = []
    for lab in labs:
        tasks = list(lab.tasks.all())
        is_completed = lab.id in completed_lab_ids
        is_in_progress = lab.id in in_progress_lab_ids
        score = user_scores.get(lab.id, 0)
        labs_data.append({
            'lab': lab,
            'task_count': len(tasks),
            'is_completed': is_completed,
            'is_in_progress': is_in_progress,
            'score': score,
        })

    return render(request, 'labs/lab_list.html', {
        'labs_data': labs_data,
        'all_categories': all_categories,
        'selected_category': category_filter,
        'selected_difficulty': difficulty_filter,
        'selected_status': status_filter,
        'search_query': search_query,
        'total_labs_count': len(labs_data),
        'completed_count': len(completed_lab_ids),
        'total_points_earned': total_points_earned,
    })


def lab_detail_view(request, slug):
    """
    Lab Details Page: Provides in-depth lab overview, scenario description,
    learning objectives, required knowledge, instructions, hints, available tasks,
    and completion criteria.
    """
    lab = get_object_or_404(Lab, slug=slug, is_published=True)
    tasks = lab.tasks.all().order_by('task_number')

    user_progress = None
    completed_task_ids = set()
    is_completed = False

    if request.user.is_authenticated:
        user_progress = LabProgress.objects.filter(user=request.user, lab=lab).first()
        if user_progress:
            is_completed = user_progress.completed
            completed_task_ids = set(user_progress.completed_tasks or [])

    return render(request, 'labs/lab_detail.html', {
        'lab': lab,
        'tasks': tasks,
        'user_progress': user_progress,
        'is_completed': is_completed,
        'completed_task_ids': completed_task_ids,
        'total_tasks_count': tasks.count(),
        'completed_tasks_count': len(completed_task_ids),
    })


@login_required
def lab_workspace_view(request, slug):
    """
    Interactive Lab Workspace: Professional split-pane cybersecurity training interface
    with instructions, task checklist, interactive simulated exercise panel,
    hint reveal, real-time score, and flag submission.
    """
    lab = get_object_or_404(Lab, slug=slug, is_published=True)
    tasks = lab.tasks.all().order_by('task_number')

    # Get or create progress
    user_progress, created = LabProgress.objects.get_or_create(
        user=request.user,
        lab=lab,
        defaults={'attempts': 1, 'score': 0, 'completed_tasks': [], 'revealed_hints': [], 'history': []}
    )

    completed_task_ids = set(user_progress.completed_tasks or [])
    revealed_hint_ids = set(user_progress.revealed_hints or [])

    # Calculate task progress percentage
    total_tasks = tasks.count()
    progress_pct = int((len(completed_task_ids) / total_tasks * 100)) if total_tasks > 0 else 0

    return render(request, 'labs/lab_workspace.html', {
        'lab': lab,
        'tasks': tasks,
        'user_progress': user_progress,
        'is_completed': user_progress.completed,
        'completed_task_ids': completed_task_ids,
        'revealed_hint_ids': revealed_hint_ids,
        'total_tasks': total_tasks,
        'progress_pct': progress_pct,
    })


@login_required
def reset_lab_view(request, slug):
    """
    Reset Lab: Archives current attempt in history and resets tasks for a fresh attempt.
    """
    if request.method != 'POST':
        return redirect('lab_workspace', slug=slug)

    lab = get_object_or_404(Lab, slug=slug, is_published=True)
    progress = LabProgress.objects.filter(user=request.user, lab=lab).first()

    if progress:
        # Archive current attempt into history
        history_entry = {
            'attempt': progress.attempts,
            'score': progress.score,
            'completed': progress.completed,
            'completed_at': progress.completed_at.isoformat() if progress.completed_at else None,
            'reset_at': timezone.now().isoformat()
        }
        history = progress.history or []
        history.append(history_entry)

        progress.completed = False
        progress.score = 0
        progress.completed_tasks = []
        progress.revealed_hints = []
        progress.completed_at = None
        progress.attempts += 1
        progress.history = history
        progress.save()

        messages.info(request, f"Lab '{lab.title}' has been reset for attempt #{progress.attempts}.")

    return redirect('lab_workspace', slug=slug)


@login_required
def complete_lab_view(request, slug):
    """
    Quick completion handler for reference/overview labs.
    """
    lab = get_object_or_404(Lab, slug=slug, is_published=True)

    progress, created = LabProgress.objects.get_or_create(user=request.user, lab=lab)
    progress.completed = True
    progress.score = lab.points
    progress.completed_at = timezone.now()
    
    # Mark all tasks as completed
    all_task_ids = list(lab.tasks.values_list('id', flat=True))
    progress.completed_tasks = all_task_ids
    progress.save()

    # Record notification & timeline activity
    try:
        from progress.activity_service import log_learning_event
        from progress.models import Notification
        log_learning_event(
            user=request.user,
            event_type=Notification.TYPE_LAB_COMPLETED,
            title=f"Completed Lab: {lab.title}",
            message=f"You successfully solved and completed practical exercise '{lab.title}' (+{lab.points} pts).",
            target_url=f"/labs/{lab.slug}/"
        )
    except Exception:
        pass

    messages.success(request, f'Congratulations! You have completed the {lab.title}.')
    return redirect('lab_detail', slug=slug)

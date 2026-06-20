from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Member, Rank, Squad, Role, Activity


def member_list(request):
    """成员花名册"""
    squad_filter = request.GET.get('squad')
    status_filter = request.GET.get('status')

    members = Member.objects.filter(is_active=True)
    if squad_filter:
        members = members.filter(squad_id=squad_filter)
    if status_filter:
        members = members.filter(status=status_filter)

    context = {
        'members': members.select_related('rank', 'squad', 'role'),
        'squads': Squad.objects.all(),
        'current_squad': squad_filter,
        'current_status': status_filter,
    }
    return render(request, 'members/list.html', context)


def member_detail(request, pk):
    """成员详情页"""
    member = get_object_or_404(Member.objects.select_related('rank', 'squad', 'role'), pk=pk)
    context = {'member': member}
    return render(request, 'members/detail.html', context)


def squad_list(request):
    """分队概览"""
    squads = Squad.objects.all()
    context = {'squads': squads}
    return render(request, 'members/squads.html', context)


def activity_list(request):
    """活动/战报记录"""
    activities = Activity.objects.all().prefetch_related('participants')[:50]
    context = {'activities': activities}
    return render(request, 'members/activities.html', context)


def activity_detail(request, pk):
    """战报详情"""
    activity = get_object_or_404(Activity, pk=pk)
    context = {'activity': activity}
    return render(request, 'members/activity_detail.html', context)


def ranks_view(request):
    """军衔体系展示"""
    ranks = Rank.objects.all()
    context = {'ranks': ranks}
    return render(request, 'members/ranks.html', context)

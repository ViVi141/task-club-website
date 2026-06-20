from django.shortcuts import render
from members.models import Member, Activity


def index(request):
    """首页"""
    recent_activities = Activity.objects.all().order_by('-date')[:5]
    active_members_count = Member.objects.filter(is_active=True).count()
    context = {
        'recent_activities': recent_activities,
        'member_count': active_members_count,
    }
    return render(request, 'home/index.html', context)


def about(request):
    """关于我们"""
    return render(request, 'home/about.html')


def rules(request):
    """规章制度"""
    return render(request, 'home/rules.html')


def contact(request):
    """联系我们"""
    return render(request, 'home/contact.html')


def recruitment(request):
    """招募"""
    return render(request, 'home/recruitment.html')

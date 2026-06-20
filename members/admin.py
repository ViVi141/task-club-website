from django.contrib import admin
from .models import Rank, Squad, Role, Member, Activity


@admin.register(Rank)
class RankAdmin(admin.ModelAdmin):
    list_display = ['order', 'name', 'abbreviation']
    list_editable = ['abbreviation']


@admin.register(Squad)
class SquadAdmin(admin.ModelAdmin):
    list_display = ['name', 'callsign']


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']
    list_filter = ['category']


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['game_id', 'rank', 'squad', 'role', 'status', 'is_active', 'attendance_rate']
    list_filter = ['rank', 'squad', 'role', 'status', 'is_active']
    search_fields = ['game_id', 'nickname', 'real_name']
    list_editable = ['is_active', 'status']


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['date', 'title', 'mission_type']
    list_filter = ['date', 'mission_type']
    filter_horizontal = ['participants']

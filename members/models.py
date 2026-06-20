from django.db import models
from django.contrib.auth.models import User


class Rank(models.Model):
    """军衔等级"""
    class Meta:
        verbose_name = '军衔'
        verbose_name_plural = '军衔'
        ordering = ['order']

    name = models.CharField('名称', max_length=50)
    abbreviation = models.CharField('缩写', max_length=20, blank=True)
    order = models.IntegerField('排序', default=0)

    def __str__(self):
        return self.name


class Squad(models.Model):
    """分队/班组"""
    class Meta:
        verbose_name = '分队'
        verbose_name_plural = '分队'

    name = models.CharField('名称', max_length=100)
    callsign = models.CharField('呼号', max_length=20, blank=True, help_text='如 ALPHA、BRAVO')
    description = models.TextField('描述', blank=True)

    def __str__(self):
        return f'{self.callsign} {self.name}' if self.callsign else self.name


class Role(models.Model):
    """兵种/职能"""
    class Meta:
        verbose_name = '兵种'
        verbose_name_plural = '兵种'

    name = models.CharField('名称', max_length=50)
    category = models.CharField('分类', max_length=20, choices=[
        ('command', '指挥部'),
        ('infantry', '步兵'),
        ('support', '支援'),
        ('special', '特种'),
        ('aviation', '航空'),
        ('logistics', '后勤'),
    ], default='infantry')
    icon = models.CharField('图标', max_length=50, blank=True, help_text='FontAwesome 图标类名')

    def __str__(self):
        return self.name


class Member(models.Model):
    """俱乐部成员"""
    class Meta:
        verbose_name = '成员'
        verbose_name_plural = '成员'
        ordering = ['-is_active', 'rank__order', 'join_date']

    STATUS_CHOICES = [
        ('active', '现役'),
        ('reserve', '预备役'),
        ('honor', '荣誉退役'),
        ('discharged', '退役'),
    ]

    user = models.OneToOneField(
        User, on_delete=models.CASCADE,
        verbose_name='关联用户', null=True, blank=True,
        help_text='关联到论坛账号'
    )
    game_id = models.CharField('游戏ID', max_length=100, unique=True)
    nickname = models.CharField('昵称', max_length=100, blank=True)
    rank = models.ForeignKey(Rank, on_delete=models.PROTECT, verbose_name='军衔', null=True, blank=True)
    squad = models.ForeignKey(Squad, on_delete=models.SET_NULL, verbose_name='分队', null=True, blank=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, verbose_name='兵种', null=True, blank=True)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='active')
    is_active = models.BooleanField('在役', default=True)

    # 个人信息
    real_name = models.CharField('真实姓名', max_length=100, blank=True)
    email = models.EmailField('邮箱', blank=True)
    phone = models.CharField('手机号', max_length=20, blank=True)
    bio = models.TextField('个人简介', blank=True)

    # 游戏信息
    arma3_profile = models.CharField('Arma3 档案名', max_length=100, blank=True)
    steam_id = models.CharField('Steam ID', max_length=50, blank=True)
    join_date = models.DateField('入伍日期', null=True, blank=True)
    last_active = models.DateTimeField('最后活跃', null=True, blank=True)
    total_hours = models.IntegerField('总游戏时长(小时)', default=0)
    attendance_rate = models.FloatField('出勤率(%)', default=0.0)

    # 勋章与备注
    awards = models.TextField('获得的勋章', blank=True, help_text='每行一个')
    notes = models.TextField('内部备注', blank=True)

    # 头像
    avatar = models.ImageField('头像', upload_to='avatars/', blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        rank_str = f'[{self.rank.abbreviation}] ' if self.rank and self.rank.abbreviation else ''
        return f'{rank_str}{self.game_id}'

    @property
    def display_name(self):
        return self.nickname or self.game_id


class Activity(models.Model):
    """活动/任务记录"""
    class Meta:
        verbose_name = '活动记录'
        verbose_name_plural = '活动记录'
        ordering = ['-date']

    title = models.CharField('任务名称', max_length=200)
    date = models.DateField('活动日期')
    description = models.TextField('描述', blank=True)
    mission_type = models.CharField('任务类型', max_length=50, blank=True)
    participants = models.ManyToManyField(Member, verbose_name='参与成员', blank=True)
    screenshots = models.TextField('截图链接', blank=True, help_text='每行一个URL')
    aar = models.TextField('战报(AAR)', blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.date} {self.title}'

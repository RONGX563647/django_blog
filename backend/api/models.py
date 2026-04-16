from django.db import models


class UserProfile(models.Model):
    nickname = models.CharField(max_length=50, verbose_name='昵称')
    title = models.CharField(max_length=100, verbose_name='职位标题')
    greeting = models.CharField(max_length=50, default='你好，我是', verbose_name='问候语')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='头像')
    bio = models.TextField(verbose_name='个人简介')
    sub_bio = models.TextField(blank=True, verbose_name='副简介')
    location = models.CharField(max_length=100, verbose_name='所在地')
    email = models.EmailField(verbose_name='邮箱')
    phone = models.CharField(max_length=20, verbose_name='电话')
    school = models.CharField(max_length=100, verbose_name='学校')
    major = models.CharField(max_length=100, verbose_name='专业')
    education_period = models.CharField(max_length=50, verbose_name='教育时间')
    courses = models.TextField(blank=True, verbose_name='课程')
    resume_pdf = models.FileField(upload_to='resumes/', blank=True, null=True, verbose_name='简历PDF')
    resume_filename = models.CharField(max_length=100, blank=True, verbose_name='简历文件名')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '用户资料'
        verbose_name_plural = '用户资料'

    def __str__(self):
        return self.nickname


class Honor(models.Model):
    profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='honors', verbose_name='用户资料')
    title = models.CharField(max_length=100, verbose_name='荣誉名称')
    description = models.TextField(verbose_name='荣誉描述')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '荣誉奖项'
        verbose_name_plural = '荣誉奖项'
        ordering = ['order']

    def __str__(self):
        return self.title


class Strength(models.Model):
    profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='strengths', verbose_name='用户资料')
    title = models.CharField(max_length=100, verbose_name='优势名称')
    description = models.TextField(verbose_name='优势描述')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '核心优势'
        verbose_name_plural = '核心优势'
        ordering = ['order']

    def __str__(self):
        return self.title


class Project(models.Model):
    name = models.CharField(max_length=100, verbose_name='项目名称')
    period = models.CharField(max_length=50, verbose_name='项目周期')
    role = models.CharField(max_length=50, verbose_name='角色')
    tech_stack = models.CharField(max_length=500, verbose_name='技术栈')
    background = models.TextField(verbose_name='项目背景')
    architecture = models.TextField(blank=True, verbose_name='技术架构')
    features = models.JSONField(default=list, verbose_name='核心功能')
    responsibilities = models.JSONField(default=list, verbose_name='工作职责')
    challenges = models.JSONField(default=list, verbose_name='技术难点')
    achievements = models.JSONField(default=list, verbose_name='项目成果')
    demo_url = models.URLField(blank=True, verbose_name='演示地址')
    source_url = models.URLField(blank=True, verbose_name='源码地址')
    thumbnail = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name='缩略图')
    is_visible = models.BooleanField(default=True, verbose_name='是否可见')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '项目作品'
        verbose_name_plural = '项目作品'
        ordering = ['order']

    def __str__(self):
        return self.name


class CarouselProject(models.Model):
    title = models.CharField(max_length=100, verbose_name='项目名称')
    description = models.CharField(max_length=200, verbose_name='项目描述')
    color = models.CharField(max_length=20, default='#3b82f6', verbose_name='颜色')
    target_progress = models.PositiveIntegerField(default=80, verbose_name='目标进度')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '轮播项目'
        verbose_name_plural = '轮播项目'
        ordering = ['order']

    def __str__(self):
        return self.title


class QuickLink(models.Model):
    name = models.CharField(max_length=50, verbose_name='链接名称')
    url = models.URLField(verbose_name='链接地址')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '快捷链接'
        verbose_name_plural = '快捷链接'
        ordering = ['order']

    def __str__(self):
        return self.name


class SkillRadar(models.Model):
    title = models.CharField(max_length=50, verbose_name='技能标题')
    labels = models.JSONField(default=list, verbose_name='技能标签')
    values = models.JSONField(default=list, verbose_name='技能值')
    fill_color = models.CharField(max_length=50, default='rgba(59, 130, 246, 0.2)', verbose_name='填充颜色')
    stroke_color = models.CharField(max_length=20, default='#3b82f6', verbose_name='描边颜色')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '技能雷达'
        verbose_name_plural = '技能雷达'
        ordering = ['order']

    def __str__(self):
        return self.title


class SocialLink(models.Model):
    name = models.CharField(max_length=50, verbose_name='社交平台名称')
    url = models.URLField(verbose_name='链接地址')
    icon = models.CharField(max_length=30, verbose_name='图标名称')
    variant = models.CharField(max_length=20, default='gray', verbose_name='样式变体')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '社交链接'
        verbose_name_plural = '社交链接'
        ordering = ['order']

    def __str__(self):
        return self.name


class RepoLink(models.Model):
    key = models.CharField(max_length=30, unique=True, verbose_name='链接键名')
    url = models.URLField(verbose_name='链接地址')

    class Meta:
        verbose_name = '仓库链接'
        verbose_name_plural = '仓库链接'

    def __str__(self):
        return self.key


class TimelineEvent(models.Model):
    TIMELINE_TYPES = [
        ('main', '主时间轴'),
        ('tech', '技术发展时间轴'),
    ]
    
    timeline_type = models.CharField(max_length=20, choices=TIMELINE_TYPES, default='main', verbose_name='时间轴类型')
    period = models.CharField(max_length=50, verbose_name='时间段')
    title = models.CharField(max_length=100, verbose_name='标题')
    role = models.CharField(max_length=50, blank=True, verbose_name='角色')
    description = models.TextField(blank=True, verbose_name='描述')
    link_type = models.CharField(max_length=20, blank=True, verbose_name='链接类型')
    link_url = models.URLField(blank=True, verbose_name='链接地址')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '时间轴事件'
        verbose_name_plural = '时间轴事件'
        ordering = ['order']

    def __str__(self):
        return f"{self.period} - {self.title}"


class SiteConfig(models.Model):
    name = models.CharField(max_length=50, verbose_name='网站名称')
    title = models.CharField(max_length=100, verbose_name='网站标题')
    description = models.TextField(verbose_name='网站描述')
    url = models.URLField(verbose_name='网站URL')
    locale = models.CharField(max_length=10, default='zh-CN', verbose_name='语言区域')
    favicon = models.CharField(max_length=100, default='/1.png', verbose_name='图标路径')
    og_image = models.CharField(max_length=100, default='/og-image.png', verbose_name='OG图片')
    avatar = models.CharField(max_length=100, default='/1.png', verbose_name='头像路径')
    blog_bg_image = models.URLField(blank=True, verbose_name='博客背景图')
    footer_copyright = models.CharField(max_length=50, verbose_name='页脚版权')
    footer_slogan = models.CharField(max_length=100, verbose_name='页脚标语')
    nav_links = models.JSONField(default=list, verbose_name='导航链接')
    giscus_config = models.JSONField(default=dict, verbose_name='Giscus配置')
    category_videos = models.JSONField(default=dict, verbose_name='分类视频配置')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '网站配置'
        verbose_name_plural = '网站配置'

    def __str__(self):
        return self.name
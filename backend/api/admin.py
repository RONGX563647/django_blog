from django.contrib import admin
from .models import (
    UserProfile, Honor, Strength, Project, CarouselProject,
    QuickLink, SkillRadar, SocialLink, RepoLink, TimelineEvent, SiteConfig
)


class HonorInline(admin.TabularInline):
    model = Honor
    extra = 1
    ordering = ['order']


class StrengthInline(admin.TabularInline):
    model = Strength
    extra = 1
    ordering = ['order']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['nickname', 'title', 'email', 'school', 'updated_at']
    inlines = [HonorInline, StrengthInline]
    fieldsets = (
        ('基本信息', {
            'fields': ('nickname', 'title', 'greeting', 'avatar', 'bio', 'sub_bio')
        }),
        ('联系方式', {
            'fields': ('location', 'email', 'phone')
        }),
        ('教育背景', {
            'fields': ('school', 'major', 'education_period', 'courses')
        }),
        ('简历', {
            'fields': ('resume_pdf', 'resume_filename')
        }),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'period', 'role', 'is_visible', 'order', 'updated_at']
    list_filter = ['is_visible']
    list_editable = ['is_visible', 'order']
    search_fields = ['name', 'tech_stack']
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'period', 'role', 'tech_stack', 'thumbnail', 'is_visible', 'order')
        }),
        ('项目详情', {
            'fields': ('background', 'architecture')
        }),
        ('功能与职责', {
            'fields': ('features', 'responsibilities')
        }),
        ('难点与成果', {
            'fields': ('challenges', 'achievements')
        }),
        ('链接', {
            'fields': ('demo_url', 'source_url')
        }),
    )


@admin.register(CarouselProject)
class CarouselProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'color', 'target_progress', 'order']
    list_editable = ['order', 'target_progress']


@admin.register(QuickLink)
class QuickLinkAdmin(admin.ModelAdmin):
    list_display = ['name', 'url', 'order']
    list_editable = ['order']


@admin.register(SkillRadar)
class SkillRadarAdmin(admin.ModelAdmin):
    list_display = ['title', 'order']
    list_editable = ['order']


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ['name', 'url', 'icon', 'variant', 'order']
    list_editable = ['order']


@admin.register(RepoLink)
class RepoLinkAdmin(admin.ModelAdmin):
    list_display = ['key', 'url']


@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = ['period', 'title', 'timeline_type', 'order']
    list_filter = ['timeline_type']
    list_editable = ['order']


@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'url', 'updated_at']
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'title', 'description', 'url', 'locale')
        }),
        ('图片资源', {
            'fields': ('favicon', 'og_image', 'avatar', 'blog_bg_image')
        }),
        ('页脚', {
            'fields': ('footer_copyright', 'footer_slogan')
        }),
        ('配置', {
            'fields': ('nav_links', 'giscus_config', 'category_videos')
        }),
    )
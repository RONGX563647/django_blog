from rest_framework import serializers
from .models import (
    UserProfile, Honor, Strength, Project, CarouselProject,
    QuickLink, SkillRadar, SocialLink, RepoLink, TimelineEvent, SiteConfig
)


class HonorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Honor
        fields = ['id', 'title', 'description', 'order']


class StrengthSerializer(serializers.ModelSerializer):
    class Meta:
        model = Strength
        fields = ['id', 'title', 'description', 'order']


class UserProfileSerializer(serializers.ModelSerializer):
    honors = HonorSerializer(many=True, read_only=True)
    strengths = StrengthSerializer(many=True, read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            'id', 'nickname', 'title', 'greeting', 'avatar', 'bio', 'sub_bio',
            'location', 'email', 'phone', 'school', 'major', 'education_period',
            'courses', 'resume_pdf', 'resume_filename', 'honors', 'strengths',
            'created_at', 'updated_at'
        ]
        extra_kwargs = {
            'nickname': {'required': False, 'allow_blank': True},
            'title': {'required': False, 'allow_blank': True},
            'bio': {'required': False, 'allow_blank': True},
            'location': {'required': False, 'allow_blank': True},
            'email': {'required': False, 'allow_blank': True},
            'phone': {'required': False, 'allow_blank': True},
            'school': {'required': False, 'allow_blank': True},
            'major': {'required': False, 'allow_blank': True},
            'education_period': {'required': False, 'allow_blank': True},
            'avatar': {'required': False},
            'resume_pdf': {'required': False},
        }


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'id', 'name', 'period', 'role', 'tech_stack', 'background',
            'architecture', 'features', 'responsibilities', 'challenges',
            'achievements', 'demo_url', 'source_url', 'thumbnail', 'is_visible',
            'order', 'created_at', 'updated_at'
        ]


class CarouselProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarouselProject
        fields = ['id', 'title', 'description', 'color', 'target_progress', 'order']


class QuickLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuickLink
        fields = ['id', 'name', 'url', 'order']


class SkillRadarSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillRadar
        fields = ['id', 'title', 'labels', 'values', 'fill_color', 'stroke_color', 'order']


class SocialLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialLink
        fields = ['id', 'name', 'url', 'icon', 'variant', 'order']


class RepoLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepoLink
        fields = ['id', 'key', 'url']


class TimelineEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimelineEvent
        fields = [
            'id', 'timeline_type', 'period', 'title', 'role', 'description',
            'link_type', 'link_url', 'order'
        ]


class SiteConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteConfig
        fields = [
            'id', 'name', 'title', 'description', 'url', 'locale',
            'favicon', 'og_image', 'avatar', 'blog_bg_image',
            'footer_copyright', 'footer_slogan', 'nav_links',
            'giscus_config', 'category_videos', 'created_at', 'updated_at'
        ]
        extra_kwargs = {
            'name': {'required': False, 'allow_blank': True},
            'title': {'required': False, 'allow_blank': True},
            'description': {'required': False, 'allow_blank': True},
            'url': {'required': False, 'allow_blank': True},
            'footer_copyright': {'required': False, 'allow_blank': True},
            'footer_slogan': {'required': False, 'allow_blank': True},
            'blog_bg_image': {'required': False, 'allow_blank': True},
        }


class ConfigSerializer(serializers.Serializer):
    profile = UserProfileSerializer()
    projects = ProjectSerializer(many=True)
    carousel_projects = CarouselProjectSerializer(many=True)
    quick_links = QuickLinkSerializer(many=True)
    skills = SkillRadarSerializer(many=True)
    social_links = SocialLinkSerializer(many=True)
    repo_links = RepoLinkSerializer(many=True)
    timeline_events = TimelineEventSerializer(many=True)
    site_config = SiteConfigSerializer()
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .lightrag_service import (
    get_lightrag_instance,
    insert_document,
    query_document,
    clear_data,
)
from .models import (
    UserProfile, Honor, Strength, Project, CarouselProject,
    QuickLink, SkillRadar, SocialLink, RepoLink, TimelineEvent, SiteConfig
)
from .serializers import (
    UserProfileSerializer, ProjectSerializer, CarouselProjectSerializer,
    QuickLinkSerializer, SkillRadarSerializer, SocialLinkSerializer,
    RepoLinkSerializer, TimelineEventSerializer, SiteConfigSerializer
)


class LightRAGInsertView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        text = request.data.get('text')
        if not text:
            return Response(
                {'error': 'Text is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            result = insert_document(text)
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LightRAGQueryView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        query = request.data.get('query')
        mode = request.data.get('mode', 'hybrid')
        
        if not query:
            return Response(
                {'error': 'Query is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        valid_modes = ['naive', 'local', 'global', 'hybrid']
        if mode not in valid_modes:
            return Response(
                {'error': f'Invalid mode. Valid modes: {valid_modes}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            result = query_document(query, mode)
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LightRAGClearView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        try:
            result = clear_data()
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LightRAGStatusView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        try:
            rag = get_lightrag_instance()
            return Response({
                'status': 'ready',
                'working_dir': str(rag.working_dir),
                'llm_model': rag.llm_model_name,
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ProfileView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        profile = UserProfile.objects.first()
        if not profile:
            # 返回空模板数据，让前端可以创建新的 profile
            default_data = {
                'nickname': '',
                'title': '',
                'greeting': '你好，我是',
                'avatar': None,
                'bio': '',
                'sub_bio': '',
                'location': '',
                'email': '',
                'phone': '',
                'school': '',
                'major': '',
                'education_period': '',
                'courses': '',
                'resume_pdf': None,
                'resume_filename': '',
                'honors': [],
                'strengths': [],
            }
            return Response({'code': 200, 'message': 'empty', 'data': default_data})
        serializer = UserProfileSerializer(profile)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})

    def put(self, request):
        profile = UserProfile.objects.first()
        data = request.data.copy()

        # 为必填字段提供默认值（如果为空）
        defaults = {
            'nickname': data.get('nickname') or '用户',
            'title': data.get('title') or '职位',
            'bio': data.get('bio') or '个人简介',
            'location': data.get('location') or '未知',
            'email': data.get('email') or 'user@example.com',
            'phone': data.get('phone') or '未知',
            'school': data.get('school') or '未知学校',
            'major': data.get('major') or '未知专业',
            'education_period': data.get('education_period') or '未知',
        }
        for key, default in defaults.items():
            if not data.get(key):
                data[key] = default

        if not profile:
            serializer = UserProfileSerializer(data=data)
            if serializer.is_valid():
                profile = serializer.save()
                return Response({'code': 200, 'message': 'created', 'data': UserProfileSerializer(profile).data})
            return Response({'code': 400, 'message': 'Validation error', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        serializer = UserProfileSerializer(profile, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'message': 'updated', 'data': serializer.data})
        return Response({'code': 400, 'message': 'Validation error', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class ProjectListView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        projects = Project.objects.filter(is_visible=True)
        serializer = ProjectSerializer(projects, many=True)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})


class ProjectDetailView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request, pk):
        try:
            project = Project.objects.get(pk=pk, is_visible=True)
            serializer = ProjectSerializer(project)
            return Response({'code': 200, 'message': 'success', 'data': serializer.data})
        except Project.DoesNotExist:
            return Response({'code': 404, 'message': 'Project not found', 'data': None}, status=status.HTTP_404_NOT_FOUND)


class CarouselView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        carousel = CarouselProject.objects.all()
        serializer = CarouselProjectSerializer(carousel, many=True)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})


class QuickLinksView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        links = QuickLink.objects.all()
        serializer = QuickLinkSerializer(links, many=True)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})


class SkillsView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        skills = SkillRadar.objects.all()
        serializer = SkillRadarSerializer(skills, many=True)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})


class SocialLinksView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        links = SocialLink.objects.all()
        serializer = SocialLinkSerializer(links, many=True)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})


class RepoLinksView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        links = RepoLink.objects.all()
        serializer = RepoLinkSerializer(links, many=True)
        data = {item['key']: item['url'] for item in serializer.data}
        return Response({'code': 200, 'message': 'success', 'data': data})


class TimelineView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        events = TimelineEvent.objects.all()
        serializer = TimelineEventSerializer(events, many=True)
        main_timeline = [e for e in serializer.data if e['timeline_type'] == 'main']
        tech_timeline = [e for e in serializer.data if e['timeline_type'] == 'tech']
        return Response({
            'code': 200,
            'message': 'success',
            'data': {
                'main': main_timeline,
                'tech': tech_timeline
            }
        })


class SiteConfigView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        config = SiteConfig.objects.first()
        if not config:
            # 返回空模板数据
            default_data = {
                'name': '',
                'title': '',
                'description': '',
                'url': '',
                'locale': 'zh-CN',
                'favicon': '/1.png',
                'og_image': '/og-image.png',
                'avatar': '/1.png',
                'blog_bg_image': None,
                'footer_copyright': '',
                'footer_slogan': '',
                'nav_links': [],
                'giscus_config': {},
                'category_videos': {},
            }
            return Response({'code': 200, 'message': 'empty', 'data': default_data})
        serializer = SiteConfigSerializer(config)
        return Response({'code': 200, 'message': 'success', 'data': serializer.data})

    def put(self, request):
        config = SiteConfig.objects.first()
        data = request.data.copy()

        # 为必填字段提供默认值（如果为空）
        defaults = {
            'name': data.get('name') or '我的网站',
            'title': data.get('title') or '个人博客',
            'description': data.get('description') or '这是一个个人博客网站',
            'url': data.get('url') or 'https://example.com',
            'footer_copyright': data.get('footer_copyright') or 'Copyright',
            'footer_slogan': data.get('footer_slogan') or '记录生活，分享知识',
        }
        for key, default in defaults.items():
            if not data.get(key):
                data[key] = default

        if not config:
            serializer = SiteConfigSerializer(data=data)
            if serializer.is_valid():
                config = serializer.save()
                return Response({'code': 200, 'message': 'created', 'data': SiteConfigSerializer(config).data})
            return Response({'code': 400, 'message': 'Validation error', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        serializer = SiteConfigSerializer(config, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'message': 'updated', 'data': serializer.data})
        return Response({'code': 400, 'message': 'Validation error', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class ConfigView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        profile = UserProfile.objects.first()
        projects = Project.objects.filter(is_visible=True)
        carousel = CarouselProject.objects.all()
        quick_links = QuickLink.objects.all()
        skills = SkillRadar.objects.all()
        social_links = SocialLink.objects.all()
        repo_links = RepoLink.objects.all()
        timeline_events = TimelineEvent.objects.all()
        site_config = SiteConfig.objects.first()
        
        data = {
            'profile': UserProfileSerializer(profile).data if profile else None,
            'projects': ProjectSerializer(projects, many=True).data,
            'carousel_projects': CarouselProjectSerializer(carousel, many=True).data,
            'quick_links': QuickLinkSerializer(quick_links, many=True).data,
            'skills': SkillRadarSerializer(skills, many=True).data,
            'social_links': SocialLinkSerializer(social_links, many=True).data,
            'repo_links': {item['key']: item['url'] for item in RepoLinkSerializer(repo_links, many=True).data},
            'timeline': {
                'main': TimelineEventSerializer([e for e in timeline_events if e.timeline_type == 'main'], many=True).data,
                'tech': TimelineEventSerializer([e for e in timeline_events if e.timeline_type == 'tech'], many=True).data,
            },
            'site_config': SiteConfigSerializer(site_config).data if site_config else None,
        }
        
        return Response({'code': 200, 'message': 'success', 'data': data})
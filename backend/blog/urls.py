"""
URL configuration for blog project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def api_info_view(request):
    return JsonResponse({
        'name': 'LightRAG 个人AI增量知识库 API',
        'version': '1.0.0',
        'endpoints': {
            'lightrag': {
                'insert': '/api/lightrag/insert/',
                'query': '/api/lightrag/query/',
                'clear': '/api/lightrag/clear/',
                'status': '/api/lightrag/status/',
            },
            'config': '/api/config/',
            'profile': '/api/profile/',
            'projects': '/api/projects/',
            'carousel': '/api/carousel/',
            'quicklinks': '/api/quicklinks/',
            'skills': '/api/skills/',
            'social': '/api/social/',
            'repo': '/api/repo/',
            'timeline': '/api/timeline/',
            'site': '/api/site/',
        },
        'admin': '/admin/',
    })


urlpatterns = [
    path('', api_info_view, name='api-info'),
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
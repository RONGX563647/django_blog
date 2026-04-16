from django.urls import path
from .views import (
    LightRAGInsertView,
    LightRAGQueryView,
    LightRAGClearView,
    LightRAGStatusView,
    ProfileView,
    ProjectListView,
    ProjectDetailView,
    CarouselView,
    QuickLinksView,
    SkillsView,
    SocialLinksView,
    RepoLinksView,
    TimelineView,
    SiteConfigView,
    ConfigView,
)

urlpatterns = [
    path('lightrag/insert/', LightRAGInsertView.as_view(), name='lightrag-insert'),
    path('lightrag/query/', LightRAGQueryView.as_view(), name='lightrag-query'),
    path('lightrag/clear/', LightRAGClearView.as_view(), name='lightrag-clear'),
    path('lightrag/status/', LightRAGStatusView.as_view(), name='lightrag-status'),
    
    path('profile/', ProfileView.as_view(), name='profile'),
    path('projects/', ProjectListView.as_view(), name='projects'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('carousel/', CarouselView.as_view(), name='carousel'),
    path('quicklinks/', QuickLinksView.as_view(), name='quicklinks'),
    path('skills/', SkillsView.as_view(), name='skills'),
    path('social/', SocialLinksView.as_view(), name='social'),
    path('repo/', RepoLinksView.as_view(), name='repo'),
    path('timeline/', TimelineView.as_view(), name='timeline'),
    path('site/', SiteConfigView.as_view(), name='site'),
    path('config/', ConfigView.as_view(), name='config'),
]
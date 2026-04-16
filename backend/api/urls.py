from django.urls import path
from .views import (
    LightRAGInsertView,
    LightRAGQueryView,
    LightRAGClearView,
    LightRAGStatusView,
)

urlpatterns = [
    path('lightrag/insert/', LightRAGInsertView.as_view(), name='lightrag-insert'),
    path('lightrag/query/', LightRAGQueryView.as_view(), name='lightrag-query'),
    path('lightrag/clear/', LightRAGClearView.as_view(), name='lightrag-clear'),
    path('lightrag/status/', LightRAGStatusView.as_view(), name='lightrag-status'),
]
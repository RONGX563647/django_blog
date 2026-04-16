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
from django.db import transaction
from rest_framework import generics, status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AboutSection, ContactLink, Post, Project, ReadingItem, SiteConfig
from .serializers import (
    AboutSectionSerializer,
    ContactLinkSerializer,
    PostSerializer,
    ProjectSerializer,
    ReadingItemSerializer,
    SiteConfigSerializer,
)


class PublishedPostListView(generics.ListAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        queryset = Post.objects.filter(status="published")
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category=category)
        return queryset


class PublishedPostDetailView(generics.RetrieveAPIView):
    serializer_class = PostSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return Post.objects.filter(status="published")


class ProjectListView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ProjectDetailView(generics.RetrieveAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    lookup_field = "slug"


class ReadingGroupedView(APIView):
    def get(self, request):
        sections = ["currently_reading", "recent", "papers", "bounced"]
        data = {}
        for section in sections:
            items = ReadingItem.objects.filter(section=section)
            data[section] = ReadingItemSerializer(items, many=True).data
        return Response(data)


class SiteConfigPublicView(generics.RetrieveAPIView):
    serializer_class = SiteConfigSerializer

    def get_object(self):
        return SiteConfig.get_solo()


class AboutCombinedView(APIView):
    def get(self, request):
        return Response(
            {
                "sections": AboutSectionSerializer(
                    AboutSection.objects.all(), many=True
                ).data,
                "contact_links": ContactLinkSerializer(
                    ContactLink.objects.all(), many=True
                ).data,
            }
        )


class PostAdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Post.objects.all()
    serializer_class = PostSerializer


class ProjectAdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ReadingItemAdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = ReadingItem.objects.all()
    serializer_class = ReadingItemSerializer


class AboutSectionAdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = AboutSection.objects.all()
    serializer_class = AboutSectionSerializer


class ContactLinkAdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = ContactLink.objects.all()
    serializer_class = ContactLinkSerializer


class SiteConfigAdminView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = SiteConfigSerializer

    def get_object(self):
        return SiteConfig.get_solo()


class ProjectReorderView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        ids = request.data.get("ids")
        if not isinstance(ids, list):
            return Response(
                {"detail": "Expected a list of ids."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            for index, project_id in enumerate(ids):
                Project.objects.filter(pk=project_id).update(sort_order=index)

        return Response({"ids": ids})


class ReadingReorderView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        ids = request.data.get("ids")
        if not isinstance(ids, list):
            return Response(
                {"detail": "Expected a list of ids."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            for index, item_id in enumerate(ids):
                ReadingItem.objects.filter(pk=item_id).update(sort_order=index)

        return Response({"ids": ids})

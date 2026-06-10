from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

public_urlpatterns = [
    path("posts/", views.PublishedPostListView.as_view(), name="public-post-list"),
    path(
        "posts/<slug:slug>/",
        views.PublishedPostDetailView.as_view(),
        name="public-post-detail",
    ),
    path("projects/", views.ProjectListView.as_view(), name="public-project-list"),
    path(
        "projects/<slug:slug>/",
        views.ProjectDetailView.as_view(),
        name="public-project-detail",
    ),
    path("reading/", views.ReadingGroupedView.as_view(), name="public-reading"),
    path("config/", views.SiteConfigPublicView.as_view(), name="public-config"),
    path("about/", views.AboutCombinedView.as_view(), name="public-about"),
]

admin_router = DefaultRouter()
admin_router.register("posts", views.PostAdminViewSet, basename="admin-post")
admin_router.register("projects", views.ProjectAdminViewSet, basename="admin-project")
admin_router.register("reading", views.ReadingItemAdminViewSet, basename="admin-reading")
admin_router.register(
    "about-sections", views.AboutSectionAdminViewSet, basename="admin-about-section"
)
admin_router.register(
    "contact-links", views.ContactLinkAdminViewSet, basename="admin-contact-link"
)

admin_urlpatterns = [
    path("projects/reorder/", views.ProjectReorderView.as_view(), name="admin-project-reorder"),
    path("reading/reorder/", views.ReadingReorderView.as_view(), name="admin-reading-reorder"),
    path("config/", views.SiteConfigAdminView.as_view(), name="admin-config"),
    path("", include(admin_router.urls)),
]

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path, re_path
from django.views.static import serve
from complaints import views as v

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", v.home, name="home"),
    path("about/", v.about, name="about"),
    path("register/", v.register, name="register"),
    path("login/", auth.LoginView.as_view(template_name="form.html", extra_context={"heading":"Log in","action":"Log in"}), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("complaints/", v.listing, name="listing"),
    path("complaints/mine/", v.listing, {"mine": True}, name="mine"),
    path("complaints/new/", v.edit, name="new"),
    path("complaints/<int:pk>/", v.detail, name="detail"),
    path("complaints/<int:pk>/edit/", v.edit, name="edit"),
    path("complaints/<int:pk>/delete/", v.delete, name="delete"),
    path("complaints/<int:pk>/support/", v.support, name="support"),
    path("dashboard/", v.dashboard, name="dashboard"),
    path("export/", v.export, name="export"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if not settings.DEBUG:
    urlpatterns += [re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT})]
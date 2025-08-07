# your_project_name/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views # Importe les vues d'authentification de Django

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('product.urls')), # Inclut les URLs de votre application de logistique

    # URLs d'authentification de Django
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    # Vous pouvez ajouter d'autres URLs d'authentification ici si nécessaire (reset de mot de passe, etc.)
]

# Ceci est essentiel pour servir les fichiers média en mode développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
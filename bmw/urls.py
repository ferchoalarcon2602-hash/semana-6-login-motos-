
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [

    path('', views.index, name='index'),
    path('videojuegos/',   views.videojuegos,  name='videojuegos'  ),
    path('motos/',  views.lista_motos,    name='lista_motos' ),

    path(  'motos/crear/', views.crear_moto,   name='crear_moto' ),

    path(   'motos/editar/<int:moto_id>/',  views.editar_moto,  name='editar_moto'  ),

    path(  'motos/eliminar/<int:moto_id>/',  views.eliminar_moto,   name='eliminar_moto'   ),
    path( "login/", auth_views.LoginView.as_view(template_name="bmw/login.html"), name="login",),
    path(   "logout/", auth_views.LogoutView.as_view(),name="logout",),
    path("registro/", views.registro, name="registro"),

]

from django.urls import path
from apps.users.views import connexion, deconnexion, incription

urlpatterns = [
    path(route="connexion/",view=connexion, name="connexion"),
    path(route="deconnexion/", view=deconnexion, name="deconnexion"),
    path(route="inscription/", view= incription, name="inscription")
]
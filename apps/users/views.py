from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth import authenticate
from .forms import InscriptionForm

# Create your views here.

def connexion(request) :

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request=request,
            username = username,
            password = password
        )

        if user is not None :

            login(request, user)
            return redirect("baseApp")

        else :

            return render(
                request=request,
                template_name="public/authentification/connexion.html",
                context={
                    "erreur" : "identifiants incorrects"
                }
            )

    return render(
        request=request,
        template_name="public/authentification/connexion.html",
        context={}
    )


def deconnexion(request):

    logout(request)

    return redirect("home")


def incription(request) :

    if request.method == "POST" :

        form = InscriptionForm(request.POST, request.FILES)

        if form.is_valid() :
            user = form.save()
            return redirect("baseApp")

    else :

        form = InscriptionForm()

    return render(
        request = request,
        template_name = "public/authentification/inscription.html",
        context = {
            "form" : form
        }
    )
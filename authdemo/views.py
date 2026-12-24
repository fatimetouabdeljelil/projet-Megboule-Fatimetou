from django.db import connection
from django.shortcuts import render
from .models import DemoUser


def login_vuln(request):
    message = None
    sql_executed = None
    user_row = None

    if request.method == "POST":
        login_input = request.POST.get("login", "")
        pwd_input = request.POST.get("password", "")

        # FAILLE : concaténation directe de la saisie dans la requête SQL
        sql_executed = (
            f"SELECT id, login, role FROM authdemo_demouser "
            f"WHERE login = '{login_input}' AND password = '{pwd_input}'"
        )

        with connection.cursor() as cursor:
            cursor.execute(sql_executed)
            user_row = cursor.fetchone()

        if user_row:
            message = f"Connexion réussie (VULNÉRABLE) : {user_row[1]} (rôle : {user_row[2]})"
        else:
            message = "Échec de connexion."

    return render(
        request,
        "authdemo/login.html",
        {
            "mode": "Version vulnérable (SQLi)",
            "message": message,
            "sql_executed": sql_executed,
        },
    )


def login_safe(request):
    message = None
    user = None

    if request.method == "POST":
        login_input = request.POST.get("login", "")
        pwd_input = request.POST.get("password", "")

        # CORRECTION : requête paramétrée via l'ORM Django
        user = DemoUser.objects.filter(login=login_input, password=pwd_input).first()

        if user:
            message = f"Connexion réussie (CORRIGÉE) : {user.login} (rôle : {user.role})"
        else:
            message = "Échec de connexion."

    return render(
        request,
        "authdemo/login.html",
        {
            "mode": "Version corrigée (ORM / Paramètres liés)",
            "message": message,
            "sql_executed": None,
        },
    )
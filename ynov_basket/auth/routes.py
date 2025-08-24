from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from ..extensions import bcrypt
from ..models.user_store import load_users, save_users

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not email or not password:
            flash("Email et mot de passe requis.", "danger")
            return redirect(url_for("auth.register"))
        users = load_users()
        if email in users:
            flash("Un compte existe déjà avec cet email.", "danger")
            return redirect(url_for("auth.login"))
        pw_hash = bcrypt.generate_password_hash(password).decode("utf-8")
        users[email] = {"password_hash": pw_hash, "created_at": datetime.utcnow().isoformat()}
        save_users(users)
        flash("Compte créé. Vous pouvez vous connecter.", "success")
        return redirect(url_for("auth.login"))
    return render_template("register.html", title=f"Créer un compte – {current_app.config['APP_NAME']}", active="register")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        users = load_users()
        user = users.get(email)
        if not user or not bcrypt.check_password_hash(user["password_hash"], password):
            flash("Identifiants invalides.", "danger")
            return redirect(url_for("auth.login"))
        session["user_email"] = email
        flash("Connecté.", "success")
        return redirect(request.args.get("next") or url_for("main.players"))
    return render_template("login.html", title=f"Connexion – {current_app.config['APP_NAME']}", active="login")

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Déconnecté.", "info")
    return redirect(url_for("auth.login"))

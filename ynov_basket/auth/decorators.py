from functools import wraps
from flask import session, redirect, url_for, request, flash

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user_email"):
            flash("Veuillez vous connecter pour accéder au contenu.", "warning")
            return redirect(url_for("auth.login", next=request.path))
        return fn(*args, **kwargs)
    return wrapper

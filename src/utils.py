from flask_jwt_extended import get_jwt_identity
from src.app import User, db
from http import HTTPStatus
from functools import wraps


def require_roles(role_name):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwarg):
            user_id = get_jwt_identity()
            user = db.get_or_404(User, user_id)

            if user.role.name != role_name:
                return {"message": "User dont have access"}, HTTPStatus.FORBIDDEN
            return f(*args, **kwarg)

        return wrapped

    return decorator


def eleva_quadrado(x):
    return x**2

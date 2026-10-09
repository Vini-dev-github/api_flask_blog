from http import HTTPStatus

from flask import Blueprint, request

from src.app import Role, db

app = Blueprint("role", __name__, url_prefix="/roles")


def _list_roles():
    roles = db.session.execute(db.select(Role)).scalars().all()
    return [{"id": role.id, "name": role.name} for role in roles]


def create_role():
    data = request.get_json()
    role = Role(name=data["name"])
    db.session.add(role)
    db.session.commit()
    return {"message": "Role Created"}, HTTPStatus.CREATED


@app.route("/", methods=["GET", "POST"])
def handle_roles():
    if request.method == "POST":
        return create_role()

    return _list_roles(), HTTPStatus.OK

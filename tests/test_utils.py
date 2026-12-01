from unittest.mock import Mock, patch
import pytest
from src.utils import eleva_quadrado, require_roles
from http import HTTPStatus


@pytest.mark.parametrize("test_input,expected", [(2, 4), (10, 100), (3, 9)])
def test_eleva_quadrado_success(test_input, expected):
    result = eleva_quadrado(test_input)
    assert result == expected


@pytest.mark.parametrize(
    "test_input, exc_class,msg",
    [
        (
            "a",
            TypeError,
            "unsupported operand type(s) for ** or pow(): 'str' and 'int'",
        ),
        (
            None,
            TypeError,
            "unsupported operand type(s) for ** or pow(): 'NoneType' and 'int'",
        ),
    ],
)
def test_eleva_quadrado_falha(test_input, exc_class, msg):
    with pytest.raises(TypeError) as exc:
        eleva_quadrado(test_input)
    assert str(exc.value) == msg


def test_require_role():
    mock_user = Mock()
    mock_user.role.name = "user"

    with patch("src.utils.get_jwt_identity"), patch(
        "src.utils.db.get_or_404", return_value=mock_user
    ):
        decorated_function = require_roles("admin")(lambda: "Success")
        result = decorated_function()
        assert result == ({"message": "User dont have access"}, HTTPStatus.FORBIDDEN)

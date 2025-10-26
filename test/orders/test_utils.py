from starlette.requests import Request
from starlette.datastructures import Headers
from starlette.types import Scope
from orders.utils import extract_token_from_header

scope1: Scope = {
    "type": "http",
    "method": "GET",
    "path": "/test",
    "headers": Headers({"Authorization": "Bearer mytoken"}).raw, 
    "client": ("127.0.0.1", 12345),
    "server": ("127.0.0.1", 8000),
    "scheme": "http",
}

scope2: Scope = {
    "type": "http",
    "method": "GET",
    "path": "/test",
    "headers": Headers({"random": "value"}).raw, 
    "client": ("127.0.0.1", 12345),
    "server": ("127.0.0.1", 8000),
    "scheme": "http",
}

def test_extract_token_from_header_has_value() : 
    token = extract_token_from_header(Request(scope1))
    assert token == 'mytoken'

def test_extract_token_from_header_no_value() : 
    token = extract_token_from_header(Request(scope2))
    assert token is None
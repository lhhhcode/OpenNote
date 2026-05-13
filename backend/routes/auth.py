from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models import UserRegister, UserLogin, TokenResponse
from services.user_service import register_user, authenticate_user
from auth import create_access_token, decode_access_token

router = APIRouter(prefix="/api/auth", tags=["auth"])
security = HTTPBearer()


@router.post("/register", response_model=TokenResponse)
def register(body: UserRegister):
    if len(body.username) < 2 or len(body.password) < 4:
        raise HTTPException(status_code=400, detail="用户名至少2位，密码至少4位")
    user = register_user(body.username, body.password)
    if not user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    token = create_access_token({"sub": user["username"]})
    return TokenResponse(access_token=token)


@router.post("/login", response_model=TokenResponse)
def login(body: UserLogin):
    user = authenticate_user(body.username, body.password)
    if not user:
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    token = create_access_token({"sub": user["username"]})
    return TokenResponse(access_token=token)


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    username = decode_access_token(credentials.credentials)
    if not username:
        raise HTTPException(status_code=401, detail="登录已过期，请重新登录")
    return username


@router.get("/me")
def get_me(username: str = Depends(get_current_user)):
    return {"username": username}
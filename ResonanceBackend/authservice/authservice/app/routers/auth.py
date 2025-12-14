from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.schemas.token import Token, RefreshTokenRequest
from app.services.auth_service import auth_service
from app.utils.dependencies import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    """
    user = await auth_service.register_user(user_data, db)
    return user


@router.post("/signin", response_model=Token)
async def signin(login_data: UserLogin, db: Session = Depends(get_db)):
    """
    Sign in specific user with email and password.
    """
    token = await auth_service.authenticate_user(login_data, db)
    return token


@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, db: Session = Depends(get_db)):
    """
    Refresh access token using refresh token.
    """
    token = await auth_service.refresh_access_token(request.refresh_token, db)
    return token


@router.get("/me", response_model=UserResponse)
async def get_my_profile(current_user: User = Depends(get_current_active_user)):
    """
    Get current logged in user profile.
    """
    return current_user

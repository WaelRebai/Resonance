# Complete Migration Guide: Authentication Service
## From Spring Boot (Java) to FastAPI (Python) + Supabase Integration

---

## 🎯 Mission Overview
You are migrating the authentication service from Spring Boot (Java 17) to FastAPI (Python) with full Supabase integration. This guide will walk you through every step systematically.

---

## 📋 Prerequisites Checklist
Before starting, ensure you have:
- [ ] Python 3.11+ installed
- [ ] pip (Python package manager) installed
- [ ] Supabase account and project created
- [ ] Supabase project URL and API keys
- [ ] PostgreSQL connection details from Supabase
- [ ] Access to the project directory: `d:\Resonance\ResonanceBackend\authservice\`

---

## 🗑️ PHASE 1: Clean Up Existing Java/Spring Boot Structure

### Step 1.1: Backup Current Implementation
**Action**: Before deleting anything, create a backup.

```bash
# Navigate to the authservice directory
cd d:\Resonance\ResonanceBackend\authservice

# Create a backup folder
mkdir authservice-java-backup

# Copy the entire authservice folder to backup
xcopy authservice authservice-java-backup /E /I /H
```

**Verification**: Check that `authservice-java-backup` folder contains all files.

---

### Step 1.2: Delete Java/Spring Boot Files
**Action**: Remove all Java-related files and directories.

Navigate to: `d:\Resonance\ResonanceBackend\authservice\authservice\`

**Delete these directories**:
```
authservice/
├── src/main/java/          [DELETE THIS]
├── src/main/resources/     [DELETE THIS]
├── src/test/               [DELETE THIS]
├── target/                 [DELETE THIS - if exists]
└── .mvn/                   [DELETE THIS - if exists]
```

**Delete these files**:
```
- pom.xml
- mvnw
- mvnw.cmd
- .gitignore (we'll create a new one)
- HELP.md (if exists)
```

**Keep these directories** (they will be restructured):
```
authservice/ [KEEP - this is your service root]
```

**Verification**: The `authservice/authservice/` directory should now be empty or nearly empty.

---

## 🐍 PHASE 2: Set Up Python FastAPI Project Structure

### Step 2.1: Create Python Project Structure
**Action**: Create the new directory structure for FastAPI.

Navigate to: `d:\Resonance\ResonanceBackend\authservice\authservice\`

Create this structure:
```
authservice/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration and environment variables
│   ├── database.py             # Database connection (Supabase PostgreSQL)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py             # User SQLAlchemy model
│   │   └── token.py            # Token model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py             # Pydantic schemas for requests/responses
│   │   └── token.py            # Token schemas
│   ├── routers/
│   │   ├── __init__.py
│   │   └── auth.py             # Authentication endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py     # Business logic for authentication
│   │   └── supabase_service.py # Supabase integration
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── jwt_handler.py      # JWT token generation and validation
│   │   ├── password.py         # Password hashing utilities
│   │   └── dependencies.py     # FastAPI dependencies
│   └── middleware/
│       ├── __init__.py
│       └── auth_middleware.py  # Authentication middleware
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   └── test_supabase.py
├── .env                        # Environment variables
├── .env.example                # Example environment file
├── .gitignore
├── requirements.txt            # Python dependencies
├── README.md
└── Dockerfile                  # Docker configuration
```

**Command to create structure** (Windows PowerShell):
```powershell
# Navigate to authservice directory
cd d:\Resonance\ResonanceBackend\authservice\authservice

# Create directories
New-Item -ItemType Directory -Path "app"
New-Item -ItemType Directory -Path "app\models"
New-Item -ItemType Directory -Path "app\schemas"
New-Item -ItemType Directory -Path "app\routers"
New-Item -ItemType Directory -Path "app\services"
New-Item -ItemType Directory -Path "app\utils"
New-Item -ItemType Directory -Path "app\middleware"
New-Item -ItemType Directory -Path "tests"

# Create __init__.py files
New-Item -ItemType File -Path "app\__init__.py"
New-Item -ItemType File -Path "app\models\__init__.py"
New-Item -ItemType File -Path "app\schemas\__init__.py"
New-Item -ItemType File -Path "app\routers\__init__.py"
New-Item -ItemType File -Path "app\services\__init__.py"
New-Item -ItemType File -Path "app\utils\__init__.py"
New-Item -ItemType File -Path "app\middleware\__init__.py"
New-Item -ItemType File -Path "tests\__init__.py"
```

**Verification**: Run `tree /F` to see the structure.

---

### Step 2.2: Create requirements.txt
**Action**: Create the Python dependencies file.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\requirements.txt`

```txt
# FastAPI and ASGI server
fastapi==0.115.5
uvicorn[standard]==0.32.1

# Supabase client
supabase==2.10.0

# Database
sqlalchemy==2.0.36
psycopg2-binary==2.9.10
alembic==1.14.0

# Authentication and security
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.17
bcrypt==4.2.1

# Environment variables
python-dotenv==1.0.1

# Data validation
pydantic==2.10.3
pydantic-settings==2.6.1
email-validator==2.2.0

# HTTP client for Supabase
httpx==0.28.1

# CORS
fastapi-cors==0.0.6

# Testing
pytest==8.3.4
pytest-asyncio==0.24.0
httpx==0.28.1

# Code quality
black==24.10.0
flake8==7.1.1
mypy==1.13.0
```

**Verification**: File should be saved in the correct location.

---

### Step 2.3: Create .env.example File
**Action**: Create an example environment file for documentation.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\.env.example`

```env
# Application Settings
APP_NAME=Resonance Auth Service
APP_VERSION=1.0.0
DEBUG=True
ENVIRONMENT=development

# Server Configuration
HOST=0.0.0.0
PORT=8001

# Supabase Configuration
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
SUPABASE_SERVICE_KEY=your-service-role-key-here

# Database Configuration (Supabase PostgreSQL)
DATABASE_URL=postgresql://postgres:your-password@db.your-project.supabase.co:5432/postgres

# JWT Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS Configuration
ALLOWED_ORIGINS=http://localhost:4200,http://localhost:3000

# API Gateway Configuration
API_GATEWAY_URL=http://localhost:8080

# Eureka Configuration (for service discovery)
EUREKA_SERVER_URL=http://localhost:8761/eureka
SERVICE_NAME=auth-service
```

---

### Step 2.4: Create .gitignore File
**Action**: Create a Python-specific gitignore file.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\.gitignore`

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Environment variables
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# Database
*.db
*.sqlite3

# Logs
*.log

# OS
.DS_Store
Thumbs.db

# Alembic
alembic/versions/*.pyc
```

---

## 🔧 PHASE 3: Implement Core Application Files

### Step 3.1: Create config.py
**Action**: Set up configuration management with Pydantic settings.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\config.py`

```python
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    app_name: str = Field(default="Resonance Auth Service")
    app_version: str = Field(default="1.0.0")
    debug: bool = Field(default=False)
    environment: str = Field(default="production")
    
    # Server
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8001)
    
    # Supabase
    supabase_url: str = Field(..., description="Supabase project URL")
    supabase_key: str = Field(..., description="Supabase anon key")
    supabase_service_key: str = Field(..., description="Supabase service role key")
    
    # Database
    database_url: str = Field(..., description="PostgreSQL connection string")
    
    # JWT
    secret_key: str = Field(..., description="Secret key for JWT encoding")
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)
    refresh_token_expire_days: int = Field(default=7)
    
    # CORS
    allowed_origins: str = Field(default="http://localhost:4200")
    
    # API Gateway
    api_gateway_url: str = Field(default="http://localhost:8080")
    
    # Eureka
    eureka_server_url: str = Field(default="http://localhost:8761/eureka")
    service_name: str = Field(default="auth-service")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def get_allowed_origins(self) -> List[str]:
        """Parse comma-separated origins into a list."""
        return [origin.strip() for origin in self.allowed_origins.split(",")]


# Global settings instance
settings = Settings()
```

---

### Step 3.2: Create database.py
**Action**: Set up SQLAlchemy database connection to Supabase PostgreSQL.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings

# Create database engine
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    echo=settings.debug
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db():
    """
    Database dependency for FastAPI endpoints.
    Yields a database session and ensures it's closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables."""
    Base.metadata.create_all(bind=engine)
```

---

### Step 3.3: Create User Model
**Action**: Define the User SQLAlchemy model.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\models\user.py`

```python
from sqlalchemy import Column, String, Boolean, DateTime, Integer
from sqlalchemy.sql import func
from app.database import Base
import uuid


class User(Base):
    """User model for authentication."""
    
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    role = Column(String, default="job_seeker")  # job_seeker, recruiter, admin
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True), nullable=True)
    
    def __repr__(self):
        return f"<User {self.email}>"
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\models\__init__.py`

```python
from app.models.user import User

__all__ = ["User"]
```

---

### Step 3.4: Create Pydantic Schemas
**Action**: Define request/response schemas.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\schemas\user.py`

```python
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema."""
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    """Schema for user registration."""
    password: str = Field(..., min_length=8, description="Password must be at least 8 characters")
    role: Optional[str] = Field(default="job_seeker", description="User role: job_seeker, recruiter, admin")


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class UserResponse(UserBase):
    """Schema for user response."""
    id: str
    is_active: bool
    is_verified: bool
    role: str
    created_at: datetime
    last_login: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    """Schema for updating user information."""
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\schemas\token.py`

```python
from pydantic import BaseModel
from typing import Optional


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token payload data."""
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


class RefreshTokenRequest(BaseModel):
    """Schema for refresh token request."""
    refresh_token: str
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\schemas\__init__.py`

```python
from app.schemas.user import UserCreate, UserLogin, UserResponse, UserUpdate
from app.schemas.token import Token, TokenData, RefreshTokenRequest

__all__ = [
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "UserUpdate",
    "Token",
    "TokenData",
    "RefreshTokenRequest"
]
```

---

### Step 3.5: Create Password Utility
**Action**: Implement password hashing functions.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\utils\password.py`

```python
from passlib.context import CryptContext

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash a plain text password."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)
```

---

### Step 3.6: Create JWT Handler
**Action**: Implement JWT token generation and validation.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\utils\jwt_handler.py`

```python
from datetime import datetime, timedelta
from jose import JWTError, jwt
from app.config import settings
from app.schemas.token import TokenData
from typing import Optional


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token."""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    
    to_encode.update({"exp": expire, "type": "access"})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def create_refresh_token(data: dict) -> str:
    """Create a JWT refresh token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=settings.refresh_token_expire_days)
    
    to_encode.update({"exp": expire, "type": "refresh"})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def decode_token(token: str) -> Optional[TokenData]:
    """Decode and validate a JWT token."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        user_id: str = payload.get("sub")
        email: str = payload.get("email")
        role: str = payload.get("role")
        
        if user_id is None:
            return None
        
        return TokenData(user_id=user_id, email=email, role=role)
    except JWTError:
        return None
```

---

### Step 3.7: Create Dependencies
**Action**: Create FastAPI dependencies for authentication.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\utils\dependencies.py`

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.utils.jwt_handler import decode_token

# OAuth2 scheme for token extraction
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/signin")


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    """
    Dependency to get the current authenticated user from JWT token.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    token_data = decode_token(token)
    if token_data is None or token_data.user_id is None:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == token_data.user_id).first()
    if user is None:
        raise credentials_exception
    
    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency to ensure the current user is active.
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    return current_user
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\utils\__init__.py`

```python
from app.utils.password import hash_password, verify_password
from app.utils.jwt_handler import create_access_token, create_refresh_token, decode_token
from app.utils.dependencies import get_current_user, get_current_active_user

__all__ = [
    "hash_password",
    "verify_password",
    "create_access_token",
    "create_refresh_token",
    "decode_token",
    "get_current_user",
    "get_current_active_user"
]
```

---

## 🔌 PHASE 4: Supabase Integration

### Step 4.1: Create Supabase Service
**Action**: Implement Supabase client integration.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\services\supabase_service.py`

```python
from supabase import create_client, Client
from app.config import settings
from typing import Optional, Dict, Any


class SupabaseService:
    """Service for interacting with Supabase."""
    
    def __init__(self):
        self.client: Client = create_client(
            settings.supabase_url,
            settings.supabase_key
        )
        self.admin_client: Client = create_client(
            settings.supabase_url,
            settings.supabase_service_key
        )
    
    async def sign_up_with_supabase(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Sign up a user using Supabase Auth.
        Returns user data or None if failed.
        """
        try:
            response = self.client.auth.sign_up({
                "email": email,
                "password": password
            })
            return response
        except Exception as e:
            print(f"Supabase signup error: {e}")
            return None
    
    async def sign_in_with_supabase(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Sign in a user using Supabase Auth.
        Returns session data or None if failed.
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            return response
        except Exception as e:
            print(f"Supabase signin error: {e}")
            return None
    
    async def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify a Supabase token."""
        try:
            user = self.client.auth.get_user(token)
            return user
        except Exception as e:
            print(f"Token verification error: {e}")
            return None
    
    async def refresh_session(self, refresh_token: str) -> Optional[Dict[str, Any]]:
        """Refresh a Supabase session."""
        try:
            response = self.client.auth.refresh_session(refresh_token)
            return response
        except Exception as e:
            print(f"Session refresh error: {e}")
            return None
    
    async def sign_out(self, token: str) -> bool:
        """Sign out a user."""
        try:
            self.client.auth.sign_out()
            return True
        except Exception as e:
            print(f"Signout error: {e}")
            return False


# Global instance
supabase_service = SupabaseService()
```

---

### Step 4.2: Create Authentication Service
**Action**: Implement business logic for authentication.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\services\auth_service.py`

```python
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.schemas.token import Token
from app.utils.password import hash_password, verify_password
from app.utils.jwt_handler import create_access_token, create_refresh_token, decode_token
from app.services.supabase_service import supabase_service
from datetime import datetime
from typing import Optional


class AuthService:
    """Authentication service handling user registration and login."""
    
    async def register_user(self, user_data: UserCreate, db: Session) -> User:
        """
        Register a new user.
        Creates user in both local database and Supabase.
        """
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Register with Supabase (optional - for unified auth)
        supabase_response = await supabase_service.sign_up_with_supabase(
            user_data.email,
            user_data.password
        )
        
        # Create user in local database
        hashed_password = hash_password(user_data.password)
        new_user = User(
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name,
            role=user_data.role
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return new_user
    
    async def authenticate_user(self, login_data: UserLogin, db: Session) -> Token:
        """
        Authenticate a user and return JWT tokens.
        """
        # Find user in database
        user = db.query(User).filter(User.email == login_data.email).first()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        # Verify password
        if not verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        # Check if user is active
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive"
            )
        
        # Update last login
        user.last_login = datetime.utcnow()
        db.commit()
        
        # Create tokens
        access_token = create_access_token(
            data={"sub": user.id, "email": user.email, "role": user.role}
        )
        refresh_token = create_refresh_token(
            data={"sub": user.id, "email": user.email, "role": user.role}
        )
        
        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer"
        )
    
    async def refresh_access_token(self, refresh_token: str, db: Session) -> Token:
        """
        Generate a new access token using a refresh token.
        """
        # Decode refresh token
        token_data = decode_token(refresh_token)
        
        if token_data is None or token_data.user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        
        # Verify user exists and is active
        user = db.query(User).filter(User.id == token_data.user_id).first()
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive"
            )
        
        # Create new tokens
        new_access_token = create_access_token(
            data={"sub": user.id, "email": user.email, "role": user.role}
        )
        new_refresh_token = create_refresh_token(
            data={"sub": user.id, "email": user.email, "role": user.role}
        )
        
        return Token(
            access_token=new_access_token,
            refresh_token=new_refresh_token,
            token_type="bearer"
        )
    
    async def get_user_by_id(self, user_id: str, db: Session) -> Optional[User]:
        """Get user by ID."""
        return db.query(User).filter(User.id == user_id).first()


# Global instance
auth_service = AuthService()
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\services\__init__.py`

```python
from app.services.auth_service import auth_service
from app.services.supabase_service import supabase_service

__all__ = ["auth_service", "supabase_service"]
```

---

## 🛣️ PHASE 5: Create API Endpoints

### Step 5.1: Create Authentication Router
**Action**: Define FastAPI endpoints for authentication.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\routers\auth.py`

```python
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
```

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\routers\__init__.py`

```python
from app.routers.auth import router as auth_router

__all__ = ["auth_router"]
```

---

## 🚀 PHASE 6: Application Entry Point & Docker

### Step 6.1: Create main.py
**Action**: Create the FastAPI application instance.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\app\main.py`

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db
from app.routers import auth_router

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Authentication Service with Supabase Integration"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Include routers
app.include_router(auth_router)


@app.on_event("startup")
async def startup_event():
    """Initialize resources on startup."""
    init_db()
    print(f"Starting {settings.app_name} v{settings.app_version} on {settings.environment} environment")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "UP",
        "service": settings.service_name,
        "version": settings.app_version
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
```

### Step 6.2: Create Dockerfile
**Action**: Configure containerization.

**File**: `d:\Resonance\ResonanceBackend\authservice\authservice\Dockerfile`

```dockerfile
# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8001

# Run command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
```

---

## 🧪 PHASE 7: Verification & Testing

### Step 7.1: Local Testing
**Action**: Verify the installation locally.

```bash
# Navigate to project root
cd d:\Resonance\ResonanceBackend\authservice\authservice

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
.\venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
copy .env.example .env

# Edit .env and add your Supabase credentials!
notepad .env

# Run the server
uvicorn app.main:app --reload --port 8001
```

### Step 7.2: Verify Endpoints
Open your browser or Postman and check:
1. **Health Check**: `http://localhost:8001/health`
2. **Docs**: `http://localhost:8001/docs` (Swagger UI)

Try these operations in Swagger UI:
1. `POST /auth/signup`
2. `POST /auth/signin`
3. `POST /auth/refresh`
4. `GET /auth/me` (authorize with token first)

---

## ✅ Migration Complete

You have successfully migrated the Authentication Service from Spring Boot to Python FastAPI with the following achievements:
- Modern, high-performance async framework (FastAPI)
- Clean, modular architecture
- Full Supabase integration
- Type-safe code with Pydantic
- Automatic documentation (Swagger UI)
- JWT token authentication

Your service is now ready for integration with the frontend!

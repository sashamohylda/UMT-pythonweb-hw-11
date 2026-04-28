from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from sqlalchemy import text

from app.database import engine, Base
from app.auth.router import router as auth_router
from app.contacts.router import router as contacts_router
from app.users.router import router as users_router


limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Contacts API", lifespan=lifespan)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Routers
app.include_router(auth_router)
app.include_router(contacts_router)
app.include_router(users_router)


# Override /users/me with rate limit
from fastapi import Depends
from app.auth.utils import get_current_user
from app.models import User
from app.schemas import UserResponse


@app.get("/users/me", response_model=UserResponse, tags=["users"])
@limiter.limit("5/minute")
async def get_me_limited(request: Request, current_user: User = Depends(get_current_user)):
    return current_user


@app.get("/healthcheck")
async def healthcheck():
    return {"status": "ok"}

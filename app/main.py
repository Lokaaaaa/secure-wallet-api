from fastapi import FastAPI

from app.api.v1 import admin, auth, wallet

app = FastAPI(title="SecureAuth & Wallet API")

app.include_router(auth.router, prefix="/api/v1")
app.include_router(wallet.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")

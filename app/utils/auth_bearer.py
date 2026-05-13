from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer

from app.utils.jwt_handler import verify_token

class JWTBearer(HTTPBearer):

    async def __call__(self, request: Request):

        credentials = await super().__call__(request)

        if credentials:

            token = credentials.credentials

            if not verify_token(token):

                raise HTTPException(
                    status_code=403,
                    detail="Invalid token"
                )

            return token

        raise HTTPException(
            status_code=403,
            detail="Invalid authorization"
        )
from typing import Optional

from pydantic import BaseModel


class UserPreference(BaseModel):

    preference: str

    optimize: Optional[str] = None

    avoid_mode: Optional[str] = None

from pydantic import BaseModel


class TransferRule(BaseModel):

    from_mode: str

    to_mode: str

    minimum_transfer_minutes: int

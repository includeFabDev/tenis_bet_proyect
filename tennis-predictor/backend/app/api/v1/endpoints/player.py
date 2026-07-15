from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter()


class PlayerResponse(BaseModel):
    player_id: int
    name: str
    country: str | None = None
    elo_overall: float | None = None
    elo_hard: float | None = None
    elo_clay: float | None = None
    elo_grass: float | None = None


# NOTE: placeholder implementation.
# Later: read from Postgres elo_ratings + players tables.
@router.get("/player/{name}", response_model=PlayerResponse)
def get_player(name: str):
    if not name.strip():
        raise HTTPException(status_code=400, detail="Player name is required")

    # Dummy response until database/ETL is implemented.
    return PlayerResponse(
        player_id=1,
        name=name.title(),
        country=None,
        elo_overall=1500.0,
        elo_hard=1500.0,
        elo_clay=1500.0,
        elo_grass=1500.0,
    )


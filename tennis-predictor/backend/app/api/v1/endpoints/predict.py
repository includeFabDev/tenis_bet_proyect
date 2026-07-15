from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()


class PredictRequest(BaseModel):
    player1: str
    player2: str
    surface: str = "Hard"  # Hard, Clay, Grass


class PredictResponse(BaseModel):
    winner: str
    probability: float


def elo_expected(elo_a: float, elo_b: float) -> float:
    # Standard logistic Elo with 400 divisor.
    return 1.0 / (1.0 + 10 ** ((elo_b - elo_a) / 400.0))


def surface_key(surface: str) -> str:
    s = (surface or "").strip().lower()
    if s.startswith("clay"):
        return "clay"
    if s.startswith("grass"):
        return "grass"
    return "hard"


# NOTE: placeholder implementation.
# Later: fetch elo ratings from Postgres and optionally apply 50/50 mix.
@router.post("/predict", response_model=PredictResponse)
def predict_match(req: PredictRequest):
    if not req.player1.strip() or not req.player2.strip():
        raise ValueError("player1 and player2 are required")

    # Dummy Elo values until ETL + Elo pipeline populate DB.
    elo1_overall = 1500.0
    elo2_overall = 1500.0

    key = surface_key(req.surface)
    # Use same dummy values for surface Elo for now.
    elo1_surface = 1500.0
    elo2_surface = 1500.0

    # 50/50 mix as described (V2 style), implemented here.
    elo1 = 0.5 * elo1_overall + 0.5 * elo1_surface
    elo2 = 0.5 * elo2_overall + 0.5 * elo2_surface

    p1 = elo_expected(elo1, elo2)
    if p1 >= 0.5:
        return PredictResponse(winner=req.player1, probability=round(p1, 4))
    return PredictResponse(winner=req.player2, probability=round(1.0 - p1, 4))


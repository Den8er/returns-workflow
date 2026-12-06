"""Illustrative merchant policy. Monetary values use USD cents."""
from enum import Enum
from fastapi import FastAPI
from pydantic import BaseModel, Field


class Condition(str, Enum):
    sealed = "sealed"
    opened = "opened"
    damaged = "damaged"


class Request(BaseModel):
    days_since_delivery: int = Field(ge=0)
    value_cents: int = Field(gt=0)
    condition: Condition


class Decision(BaseModel):
    rule: str
    outcome: str
    owner: str


api = FastAPI(title="Return desk · Возвраты", version="1.0")


@api.post("/decisions", response_model=Decision)
def decide(request: Request):
    if request.condition == Condition.damaged:
        return Decision(rule="R1", outcome="review", owner="claims")
    if request.days_since_delivery > 30:
        return Decision(rule="R2", outcome="decline", owner="support")
    if request.condition == Condition.opened or request.value_cents >= 20000:
        return Decision(rule="R3", outcome="review", owner="operations")
    return Decision(rule="R4", outcome="approve", owner="warehouse")

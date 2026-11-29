from pydantic import BaseModel


class CarBase(BaseModel):
  brand: str
  model: str
  year: int
  price_eur: float
  kilometer: int
  fuel_type: str
  hp: int
  location: str
  source_url: str | None = None


class CarCreate(CarBase):
  pass


class CarResponse(CarBase):
  id: int

  class Config:
    from_attributes = True


class MarketStatsResponse(BaseModel):
  brand: str
  model: str
  average_price: float
  average_kilometer: float
  total_listings: int
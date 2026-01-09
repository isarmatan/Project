import datetime as dt

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class ParkingLotModel(Base):
    """Persisted (globally shared) parking lot definition.

    This is intentionally a *simple* table:
    - The grid is stored as JSON text in `grid_json` (width/height + cells),
      which avoids a complex relational schema for every cell.
    - `name` is unique so the frontend can display a global list of saved lots
      and users can select by name.
    """

    __tablename__ = "parking_lots"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    grid_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime, default=dt.datetime.utcnow, nullable=False)

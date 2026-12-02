from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import  Mapped, mapped_column
from app.models.base import Base

# Integrations model -- Handles the info for dynamically fetching data from services, this also provides a unique ID to cache. Avoiding constant table searching.
class Integrations(Base):
    __TableName__ = "integrations"

    # used to cache return values in order to make pulling keys and urls much faster.
    item_id: Mapped[int] = mapped_column(primary_key=True, unique=True)
    # service_name and user_id are used here as a way to find the item_id in order to pull both the api_key and
    # api_url values for pulling data from integrations. item_id should be cached whenever possible in order to
    # prevent having to run this table constantly to pull keys.
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    service_name: Mapped[str] = mapped_column(String(128), index=True)
    # as stated above these two values will be used to actually pull data from integrations.
    api_key: Mapped[str] = mapped_column(String(512))
    api_url: Mapped[str] = mapped_column(String(512))


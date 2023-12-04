from models.abstract_model import AbstractModel
from database.db import db


class LanguageModel(AbstractModel):
    _collection = db["languages"]

    def __init__(self, data: dict) -> None:
        super().__init__(data)

    def to_dict(self) -> dict:
        return {
            "name": self.data["name"],
            "acronym": self.data["acronym"],
        }

    def list_dicts() -> list[dict]:
        return [language.to_dict() for language in LanguageModel.find()]

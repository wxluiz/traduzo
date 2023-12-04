import json
from src.models.history_model import HistoryModel


# Req. 7
def test_request_history():
    mock = {
        "text_to_translate": "Hello, I like videogame",
        "translate_from": "en",
        "translate_to": "pt",
    }

    history_data = json.loads(HistoryModel.list_as_json())

    assert {
        "text_to_translate": history_data[0]["text_to_translate"],
        "translate_from": history_data[0]["translate_from"],
        "translate_to": history_data[0]["translate_to"],
    } == mock

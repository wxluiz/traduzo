import json
from src.models.history_model import HistoryModel


# Req. 7
def test_request_history():
    mock = {
        "text_to_translate": "Hello, I like videogame",
        "translate_from": "en",
        "translate_to": "pt",
    }

    assert {
        "text_to_translate": json.loads(HistoryModel.list_as_json())[0][
            "text_to_translate"
        ],
        "translate_from": json.loads(HistoryModel.list_as_json())[0][
            "translate_from"
        ],
        "translate_to": json.loads(HistoryModel.list_as_json())[0][
            "translate_to"
        ],
    } == mock

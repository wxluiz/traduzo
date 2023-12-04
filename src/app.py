from flask import Flask, request, jsonify
from deep_translator import GoogleTranslator

from models.language_model import LanguageModel
from models.history_model import HistoryModel
from controllers.admin_controller import admin_controller

from os import environ
from waitress import serve


app = Flask(__name__)
app.template_folder = "views/templates"
app.static_folder = "views/static"

app.register_blueprint(admin_controller, url_prefix="/admin")


def start_server(host="0.0.0.0", port=8000):
    if environ.get("FLASK_ENV") != "production":
        return app.run(debug=True, host=host, port=port)
    else:
        serve(app, host=host, port=port)


@app.route("/", methods=["GET"])
def get_html():
    languages = LanguageModel.list_dicts()

    data = {
        "languages": languages,
        "text_to_translate": "O que deseja traduzir?",
        "translate_from": "pt",
        "translate_to": "en",
        "translated": "What do you want to translate?",
    }

    return app.jinja_env.get_template("index.html").render(data)


@app.route("/", methods=["POST"])
def post_translate():
    languages = LanguageModel.list_dicts()

    text_to_translate = request.form.get("text-to-translate")
    translate_from = request.form.get("translate-from")
    translate_to = request.form.get("translate-to")

    translated = GoogleTranslator(
        source=translate_from, target=translate_to
    ).translate(text_to_translate)

    data = {
        "languages": languages,
        "text_to_translate": text_to_translate,
        "translate_from": translate_from,
        "translate_to": translate_to,
        "translated": translated,
    }

    HistoryModel(
        {
            "text_to_translate": text_to_translate,
            "translate_from": translate_from,
            "translate_to": translate_to,
        }
    ).save()

    return app.jinja_env.get_template("index.html").render(data)


@app.route("/reverse", methods=["POST"])
def post_translate_reverse():
    languages = LanguageModel.list_dicts()

    text_to_translate = request.form.get("text-to-translate")
    translate_to = request.form.get("translate-from")
    translate_from = request.form.get("translate-to")

    translated = GoogleTranslator(
        source=translate_to, target=translate_from
    ).translate(text_to_translate)

    data = {
        "languages": languages,
        "text_to_translate": translated,
        "translate_from": translate_from,
        "translate_to": translate_to,
        "translated": text_to_translate,
    }

    HistoryModel(
        {
            "text_to_translate": text_to_translate,
            "translate_from": translate_to,
            "translate_to": translate_from,
        }
    ).save()

    return app.jinja_env.get_template("index.html").render(data)


@app.route("/history/", methods=["GET"])
def get_history():
    history_data = HistoryModel.list_as_json()

    return jsonify({"history": history_data}), 200


if __name__ == "__main__":
    start_server()

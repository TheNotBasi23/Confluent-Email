from flask import Flask, request, jsonify
import requests
app = Flask(__name__)


# 1. Microsoft sends a validation challenge first — you must echo it back

webhookURL = "https://discord.com/api/webhooks/1486191403754196993/qfCDtZ7-iFQ1nyKsy_h0fSA42qgBvlvI9PlnGyciZ4MDQwV2HAlZDrtIDD0-ofZjgx83"
@app.route("/webhook", methods=["POST"])
def webhook():

    data = request.json
    email = data["email"]

    name, domain = email.split("@")

    if domain == "confluent.io":
        discordData = {"content": f"You have recieved an email from Confluent ({name}) !!!! @everyone "}
        requests.post(webhookURL,json = discordData)


    return jsonify(None)


if __name__ == "__main__":
    app.run(port=5000, debug=True)




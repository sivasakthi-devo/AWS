import os
import boto3
from flask import Flask, render_template

app = Flask(__name__)

region = os.environ.get("AWS_REGION", "us-east-1")
runtime_arn = os.environ["RUNTIME_ARN"]
client_id = os.environ["COGNITO_WEB_CLIENT_ID"]

cognito = boto3.client("cognito-idp", region_name=region)

response = cognito.initiate_auth(
    ClientId=client_id,
    AuthFlow="USER_PASSWORD_AUTH",
    AuthParameters={
        "USERNAME": "workshopuser@example.com",
        "PASSWORD": "WorkshopPass1!"
    }
)

token = response["AuthenticationResult"]["AccessToken"]

print("Authenticated as workshopuser@example.com")
print("Runtime ARN:", runtime_arn)

@app.route("/")
def index():
    return render_template(
        "index.html",
        token=token,
        runtime_arn=runtime_arn,
        region=region
    )

@app.after_request
def no_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    return response

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8501,
        debug=False,
        use_reloader=False
    )

from google.cloud import texttospeech
from google.oauth2 import service_account
from step_1_1 import IN_DIR

def tts_client() -> texttospeech.TextToSpeechClient:
    path = IN_DIR / "jy-hmbp-tts-test-7c75de6cf0f0.json"
    cred = service_account.Credentials.from_service_account_file(path)
    return texttospeech.TextToSpeechClient(credentials=cred)
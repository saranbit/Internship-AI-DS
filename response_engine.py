from backend.app.services.conversation_service import generate_chat_response


def generate_response(user_text, session_id="default"):
    return generate_chat_response(user_text, session_id)["response"]

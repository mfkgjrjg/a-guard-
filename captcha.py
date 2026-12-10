import secrets

pending_verifications = {}

def create_challenge(user_id):
    code = secrets.randbelow(9000) + 1000
    pending_verifications[user_id] = code
    return code

def verify_user(user_id, answer):
    expected = pending_verifications.get(user_id)

    if expected is None:
        return False

    if str(answer).strip() == str(expected):
        del pending_verifications[user_id]
        return True

    return False

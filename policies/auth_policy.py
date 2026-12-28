"""Local authentication state rules; symbolic fixture labels only."""
def successful_login(anonymous_session):
    return {"new_session": "S_NEW", "old_session": anonymous_session, "old_session_valid": False}

def logout(authenticated_session):
    return {"session": authenticated_session, "valid": False}

def redeem_recovery(account, bound_account, now, expiry, used):
    if used:
        return False, used, "token already used"
    if account != bound_account:
        return False, used, "token bound to a different account"
    if now >= expiry:
        return False, used, "token expired"
    return True, True, "accepted; token marked used"

def failed_login_response():
    return {"status": 401, "message": "Login failed"}

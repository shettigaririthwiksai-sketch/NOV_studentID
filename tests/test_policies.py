from policies.object_policy import can_view
from policies.fetch_policy import approve_fetch
from policies.auth_policy import successful_login, logout, redeem_recovery, failed_login_response

# Object authorization fixtures
assert can_view({"name":"Alice","role":"user","tenant":"A"},{"owner":"Alice","tenant":"A"})
assert not can_view({"name":"Alice","role":"user","tenant":"A"},{"owner":"Bob","tenant":"A"})
assert can_view({"name":"Cara","role":"manager","tenant":"A"},{"owner":"Bob","tenant":"A"})
assert not can_view({"name":"Guest","role":"anonymous","tenant":None},{"owner":"Alice","tenant":"A"})

# Fetch fixtures and fail-closed edge cases
good={"scheme":"https","hostname":"assets.mercury.test","port":443,"address_class":"public","redirect":"none"}
assert approve_fetch(good)[0]
assert not approve_fetch({})[0]
unknown={**good,"address_class":"unrecognized"}
assert not approve_fetch(unknown)[0]

# Authentication state fixtures
login=successful_login("S0")
assert login["new_session"]=="S_NEW" and login["old_session_valid"] is False
assert logout("S1")["valid"] is False
assert redeem_recovery("Alice","Alice",10,20,False)[0] is True
assert redeem_recovery("Alice","Alice",11,20,True)[0] is False
assert redeem_recovery("Alice","Alice",21,20,False)[0] is False
assert failed_login_response()=={"status":401,"message":"Login failed"}
print("All local fixture tests passed.")

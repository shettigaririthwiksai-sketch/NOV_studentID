"""Pure local invoice-view authorization policy; no server or database access."""
def can_view(actor, invoice):
    if not isinstance(actor, dict) or not isinstance(invoice, dict):
        return False
    role = actor.get("role")
    if role == "user":
        return bool(actor.get("name")) and actor.get("name") == invoice.get("owner")
    if role == "manager":
        tenant = actor.get("tenant")
        return bool(tenant) and tenant == invoice.get("tenant")
    return False

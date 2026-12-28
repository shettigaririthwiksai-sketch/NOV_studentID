"""Pure local destination metadata policy; deliberately performs no DNS/HTTP calls."""
def approve_fetch(metadata):
    required = {"scheme", "hostname", "port", "address_class", "redirect"}
    if not isinstance(metadata, dict) or not required.issubset(metadata):
        return False, "missing metadata"
    if metadata["scheme"] != "https":
        return False, "scheme must be https"
    if metadata["hostname"] != "assets.mercury.test":
        return False, "hostname is not the exact approved host"
    if metadata["port"] != 443:
        return False, "port must be 443"
    if metadata["address_class"] != "public":
        return False, "address class must be public"
    if metadata["redirect"] != "none":
        return False, "redirects are not allowed"
    return True, "all local metadata checks passed"

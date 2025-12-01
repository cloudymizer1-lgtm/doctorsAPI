from rest_framework.throttling import SimpleRateThrottle

class ReviewsScopedThrottle(SimpleRateThrottle):
    scope = "reviews-scope"

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            ident = request.user.username
        else:
            ident = request.META.get("REMOTE_ADDR", "")
        return f"throttle_{self.scope}_{ident}"

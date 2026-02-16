from django.urls import reverse
from django.shortcuts import redirect

class RedirectAuthenticateUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # If user is logged in
        if request.user.is_authenticated:

            # URLs the logged-in user should NOT access
            paths_to_redirect = [
                reverse("login"),
                reverse("register"),
            ]

            # If user is trying to visit login or register → redirect to home
            if request.path in paths_to_redirect:
                return redirect(reverse("index"))

        # IMPORTANT FIX
        response = self.get_response(request)
        return response


class RestrictUnauthenticateUserMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self, request):
        restricted_path = [reverse("dashboard")]

        if not request.user.is_authenticated and request.path in restricted_path:
            return redirect(reverse("login"))
        
        response = self.get_response(request)
        return response
from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse


class ForcePasswordChangeMiddleware:
    """
    Redirect users to the forced password change view while they still have the
    `must_change_password` flag enabled.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self._process_request(request)
        if response:
            return response
        return self.get_response(request)

    def _process_request(self, request):
        user = getattr(request, 'user', None)
        if not (user and user.is_authenticated and user.must_change_password):
            return None

        allowed_paths = {
            reverse('personnel:force_password_change'),
            reverse('logout'),
        }

        if request.path in allowed_paths:
            return None

        static_url = getattr(settings, 'STATIC_URL', '')
        media_url = getattr(settings, 'MEDIA_URL', '')

        if (static_url and request.path.startswith(static_url)) or (
            media_url and request.path.startswith(media_url)
        ):
            return None

        return redirect('personnel:force_password_change')



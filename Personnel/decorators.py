from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse


def approval_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        user = request.user
        if user.is_authenticated and not user.is_approved:
            messages.warning(request, "لطفاً تا تایید سرپرست صبر کنید.")
            return redirect(reverse('personnel:dashboard'))
        return view_func(request, *args, **kwargs)

    return _wrapped



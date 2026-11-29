"""Views of the profiles app: list of profiles and profile detail."""

import logging

from django.http import Http404
from django.shortcuts import render

from .models import Profile

logger = logging.getLogger(__name__)


# Sed placerat quam in pulvinar commodo. Nullam laoreet consectetur ex, sed consequat libero
# pulvinar eget. Fusc faucibus, urna quis auctor pharetra, massa dolor cursus neque, quis dictum
# lacus d
def index(request):
    """Display the list of all profiles.

    Args:
        request: The incoming HTTP request.

    Returns:
        HttpResponse: The rendered profiles/index.html page.
    """
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


# Aliquam sed metus eget nisi tincidunt ornare accumsan eget lac laoreet neque quis, pellentesque
# dui. Nullam facilisis pharetra vulputate. Sed tincidunt, dolor id facilisis fringilla, eros leo
# tristique lacus, it. Nam aliquam dignissim congue. Pellentesque habitant morbi tristique senectus
# et netus et males
def profile(request, username):
    """Display the user details and favorite city of one profile.

    Args:
        request: The incoming HTTP request.
        username: Username of the profile owner, taken from the URL.

    Returns:
        HttpResponse: The rendered profiles/profile.html page.

    Raises:
        Http404: No profile belongs to this username.
    """
    try:
        profile = Profile.objects.get(user__username=username)
    except Profile.DoesNotExist:
        logger.warning('Profile not found: username=%s', username)
        raise Http404('Profile not found')
    context = {'profile': profile}
    return render(request, 'profiles/profile.html', context)

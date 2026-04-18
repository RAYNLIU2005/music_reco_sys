"""Offline music recommendation job entry points.

The legacy article pipeline was removed during the music-domain migration.
These functions keep the scheduler importable and document the remaining
offline workflow boundaries until the full offline jobs are rebuilt.
"""


def update_song_profile():
    return "song-profile-skip"


def update_user_profile():
    return "user-profile-skip"


def update_recall():
    return "recall-skip"


def update_ctr_feature():
    return "ctr-feature-skip"

from typing import Union
from .enums import Usage


def _normalize_usage(usage: Union[Usage, str]) -> Usage:
    if isinstance(usage, Usage):
        return usage
    if isinstance(usage, str):
        try:
            return Usage[usage]
        except KeyError:
            # Try tolerant matching against enum values
            for member in Usage:
                if member.value == usage:
                    return member
    raise ValueError(f"Unknown usage: {usage}")


def is_conversation_based(usage: Union[Usage, str]) -> bool:
    u = _normalize_usage(usage)
    return u in [Usage.COURSE, Usage.SHORTS_COURSE]


def is_reading_based(usage: Union[Usage, str]) -> bool:
    u = _normalize_usage(usage)
    return u in [Usage.READING_COURSE]


def is_skills_based(usage: Union[Usage, str]) -> bool:
    u = _normalize_usage(usage)
    return u in [Usage.SKILLS_COURSE]
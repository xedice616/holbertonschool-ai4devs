#!/usr/bin/env python3
"""Collect tags for blog posts."""


def add_tag(tag, tags=None):
    """Append a tag to tags and return the list.

    When no list is given, a new list must be started.
    """
    if tags is None:
        tags = []
    tags.append(tag.strip().lower())
    return tags


if __name__ == "__main__":
    first_post = add_tag("Python")
    second_post = add_tag("Debugging")
    print(first_post)   # expected ['python']
    print(second_post)  # expected ['debugging']

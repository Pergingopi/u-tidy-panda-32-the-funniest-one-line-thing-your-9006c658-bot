#!/usr/bin/env python3
"""A dying laptop's last words.

Battery at 1%, screen flickering, fan screaming. The machine gets one
final sentence before the screen goes dark, and it spends it on the
thing it truly loved: its browser tabs.
"""


def dying_laptop_line():
    """Compose the laptop's farewell, one line, no encore."""
    tabs = 47
    confession = "even the ones I never read"
    return "Tell my {} tabs I loved them - {}".format(tabs, confession)


def say_last_words():
    """Print the farewell exactly once."""
    print(dying_laptop_line())


if __name__ == "__main__":
    say_last_words()

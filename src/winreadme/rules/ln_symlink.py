from ..shell import split_words
from . import Match, Rule


def check(command):
    for segment in command.segments:
        words = split_words(segment)

        if len(words) != 4 or words[0] != "ln" or words[1] != "-s":
            continue

        source = words[2]
        link = words[3]

        suggestion = (
            f"New-Item -ItemType SymbolicLink -Path {link} -Target {source}"
        )

        yield Match(
            segment,
            suggestion,
            "Creating symbolic links usually requires PowerShell opened as administrator",
        )


RULE = Rule(
    "ln-symlink",
    '"ln -s" creates a symbolic link, but PowerShell uses different arguments',
    check,
)

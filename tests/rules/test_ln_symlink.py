from helpers import notes, suggestions


def test_flags():
    command = "ln -s source.txt link.txt"

    assert suggestions("ln-symlink", command) == [
        "New-Item -ItemType SymbolicLink -Path link.txt -Target source.txt"
    ]

    assert notes("ln-symlink", command) == [
        "Creating symbolic links usually requires PowerShell opened as administrator"
    ]


def test_leaves_unrelated_commands_alone():
    commands = [
        "ln source.txt link.txt",
        "ln -sf source.txt link.txt",
        "echo ln -s source.txt link.txt",
        "docker run --link container",
    ]

    for command in commands:
        assert suggestions("ln-symlink", command) == []

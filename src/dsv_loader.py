from typing import List

COMMENT_START = '#'

def load(filename: str) -> List[str]:
    out = []

    with open(filename, "r") as f:
        for line in f.readlines():
            if len(line) > 0 and line[0] != COMMENT_START:
                out.append(line.strip())

    return out

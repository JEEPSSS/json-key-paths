import argparse
import json
import sys
from collections.abc import Iterator
from pathlib import Path


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate object key {key!r}")
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise ValueError(f"invalid JSON constant {value}")


def terminal_paths(value: object, pointer: str = "") -> Iterator[str]:
    if isinstance(value, dict) and value:
        for key, child in value.items():
            segment = key.replace("~", "~0").replace("/", "~1")
            yield from terminal_paths(child, f"{pointer}/{segment}")
    elif isinstance(value, list) and value:
        for index, child in enumerate(value):
            yield from terminal_paths(child, f"{pointer}/{index}")
    else:
        yield pointer


def main() -> int:
    parser = argparse.ArgumentParser(description="Print JSON Pointers for a JSON document's leaves.")
    parser.add_argument("input", nargs="?", default="-", help="UTF-8 JSON path, or - for stdin")
    args = parser.parse_args()

    try:
        if args.input == "-":
            source = sys.stdin.buffer.read().decode("utf-8-sig")
        else:
            source = Path(args.input).read_text(encoding="utf-8-sig")
        value = json.loads(
            source, object_pairs_hook=unique_object, parse_constant=reject_constant,
            parse_int=str, parse_float=str,
        )
        pointers = list(terminal_paths(value))
    except (OSError, ValueError, RecursionError) as error:
        print(f"json-key-paths: {error}", file=sys.stderr)
        return 2
    print(json.dumps(pointers, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

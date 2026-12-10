"""Command line entry point.

    shamy-tashih "thilm rw]d"                  clean Arabic typos
    shamy-tashih --to ar "thilm rw]d"          type the same keys in Arabic
    shamy-tashih --to ru --from us "ghbdtn"    ... and in Russian
    shamy-tashih --detect "ghbdtn"             rank the readings of a line
    shamy-tashih --layouts                     list the layouts
"""

from __future__ import annotations

import argparse
import sys

from . import __version__, convert, detect, fix, layout_names, looks_mislaid, recover, to_latin_keys


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="shamy_tashih",
        description="Recover text typed on the wrong keyboard layout, and clean Arabic typos.",
    )
    parser.add_argument("text", nargs="*", help="text to work on; reads standard input when empty")
    parser.add_argument("--to", metavar="LAYOUT", help="layout the text was meant to be in, such as ar or ru")
    parser.add_argument("--from", dest="source", metavar="LAYOUT", help="layout that was actually active (default: US)")
    parser.add_argument("--detect", action="store_true", help="rank the possible readings instead of choosing one")
    parser.add_argument("--recover", action="store_true", help="choose a reading only when it is convincing")
    parser.add_argument("--layouts", action="store_true", help="list the known layouts and exit")
    parser.add_argument("--layout", action="store_true", help="decode wrong-layout Arabic")
    parser.add_argument("--digits", action="store_true", help="convert Arabic-Indic digits to ASCII digits")
    parser.add_argument("--to-latin", action="store_true", help="print the US keys for Arabic-layout text")
    parser.add_argument("--version", action="version", version="shamy-tashih " + __version__)
    args = parser.parse_args(argv)

    if args.to_latin:
        for flag, supplied in (
            ("--layout", args.layout),
            ("--to", args.to is not None),
            ("--from", args.source is not None),
            ("--detect", args.detect),
            ("--recover", args.recover),
            ("--layouts", args.layouts),
            ("--digits", args.digits),
        ):
            if supplied:
                parser.error(f"--to-latin cannot be used with {flag}")

    if args.layouts:
        sys.stdout.write(" ".join(layout_names()) + "\n")
        return 0

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if not text:
        parser.error("nothing to work on: pass text or pipe it in")

    if args.detect:
        for candidate in detect(text):
            mark = " (needs an input method)" if candidate.needs_ime else ""
            sys.stdout.write("%s%s\n" % (candidate, mark))
        return 0

    if args.to_latin:
        result = to_latin_keys(text)
    elif args.to:
        result = convert(text, args.source or "us", args.to)
    elif args.recover or args.layout:
        result = recover(text, target="ar" if args.layout else "")
        if args.layout and not looks_mislaid(text) and result == text:
            sys.stderr.write("note: the input does not look like wrong-layout text, so no layout change was made\n")
    else:
        result = fix(text, digits=args.digits)

    sys.stdout.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

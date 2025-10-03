#!/usr/bin/env python3
import sys
import argparse


def parse_args():
    parser = argparse.ArgumentParser(prog='echo-cli', description='Receive text input and print it out.')
    parser.add_argument('text', nargs='*', help='Text to print. If omitted, stdin is read.')
    parser.add_argument('-n','--no-newline', action='store_true', help='Do not print trailing newline')
    return parser.parse_args()


def main():
    args = parse_args()
    if args.text:
        out = ' '.join(args.text)
    else:
        # Read from stdin (works with pipes). If interactive without input, this will wait for EOF.
        try:
            out = sys.stdin.read() or ''
        except Exception:
            out = ''

    # Normalize None
    if out is None:
        out = ''

    # By default ensure a single trailing newline unless --no-newline
    if args.no_newline:
        end = ''
    else:
        end = '\n'

    # Avoid duplicating newlines: strip existing trailing newlines and add one if needed
    out = out.rstrip('\n')

    sys.stdout.write(out + end)


if __name__ == '__main__':
    main()

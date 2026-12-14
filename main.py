"""sidis: compact text utility for indent detect (python)"""
import sys

def run(args: list[str]) -> int:
    print("sidis: indent-detect ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

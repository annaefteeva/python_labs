import argparse
from pathlib import Path
import sys
from stats import StationStats

def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()

    stations = dict()

    try:
        with open(args.path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                name, temperature = line.split(";")
                temperature = int(temperature.replace(".", ""))
                stats = stations.get(name)

                if stats is None:
                    stats = StationStats()
                    stations[name] = stats

                stats.update(temperature)
    except FileNotFoundError:
        print("╨д╨░╨╣╨╗ ╨╜╨╡ ╨╜╨░╨╣╨┤╨╡╨╜", file=sys.stderr)
        return

    except OSError:
        print("╨Э╨╡ ╤Г╨┤╨░╨╗╨╛╤Б╤М ╨╛╤В╨║╤А╤Л╤В╤М ╨╕╨╗╨╕ ╨┐╤А╨╛╤З╨╕╤В╨░╤В╤М ╤Д╨░╨╣╨╗", file=sys.stderr)
        return

    for name in sorted(stations):
        print(f"{name};{stations[name]}")

if __name__ == "__main__":
    main()

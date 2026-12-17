import argparse
from pathlib import Path
import sys
from multiprocessing import Pool
from stats import StationStats

def process_part(args):
    path, start, end = args
    stations = dict()

    with open(path, "rb") as f:
        f.seek(start)
        position = start

        while position < end:
            line = f.readline()
            if not line:
                break

            position += len(line)
            separator = line.find(b";")
            name = line[:separator]
            raw = line[separator + 1:]
            temperature = int(raw.replace(b".", b""))

            stats = stations.get(name)

            if stats is None:
                stations[name] = [temperature, temperature, temperature, 1]
            else:
                if temperature < stats[0]:
                    stats[0] = temperature

                stats[1] += temperature

                if temperature > stats[2]:
                    stats[2] = temperature

                stats[3] += 1

    return stations

def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()

    try:
        with open(args.path, "rb") as f:
            size = f.seek(0, 2)
            boundaries = [0]

            for i in range(1, 4):
                f.seek(size * i // 4)
                f.readline()
                boundaries.append(f.tell())

            boundaries.append(size)

        parts = [
            (args.path, boundaries[i], boundaries[i + 1])
            for i in range(4)
        ]

        with Pool(4) as pool:
            results = pool.map(process_part, parts)

    except FileNotFoundError:
        print("Файл не найден", file=sys.stderr)
        return

    except OSError:
        print("Не удалось открыть или прочитать файл", file=sys.stderr)
        return

    stations = dict()

    for result in results:
        for name, stats in result.items():
            current = stations.get(name)

            if current is None:
                stations[name] = stats
            else:
                current[0] = min(current[0], stats[0])
                current[1] += stats[1]
                current[2] = max(current[2], stats[2])
                current[3] += stats[3]

    for stats in stations.values():
        total = stats[1]
        count = stats[3]

        if total >= 0:
            stats[1] = (total * 2 + count) // (2 * count)
        else:
            stats[1] = -((-total * 2 + count - 1) // (2 * count))

        stats.pop()

    for name in sorted(stations):
        min_temperature, mean_temperature, max_temperature = stations[name]

        print(f"{name.decode('utf-8')};"
              f"{min_temperature / 10:.1f};"
              f"{mean_temperature / 10:.1f};"
              f"{max_temperature / 10:.1f}")


if __name__ == "__main__":
    main()
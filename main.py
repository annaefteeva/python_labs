import argparse
from pathlib import Path
import sys
import math

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()

    stations = dict()

    try:
        with open(args.path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                name, temperature = line.split(";")
                temperature = float(temperature)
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
    except FileNotFoundError:
        print("Файл не найден", file=sys.stderr)
        return

    except OSError:
        print("Не удалось открыть или прочитать файл", file=sys.stderr)
        return

    for stats in stations.values():
        average_temperature = stats[1] / stats[3]
        stats[1] = math.floor(average_temperature * 10 + 0.5) / 10
        stats.pop()

    sorted_stations = sorted(stations)

    for name in sorted_stations:
        min_temperature, mean_temperature, max_temperature = stations[name]
        print(f"{name};{min_temperature:.1f};"
              f"{mean_temperature:.1f};{max_temperature:.1f}")

if __name__ == "__main__":
    main()
import sys


def parse_ints(args: list[str]) -> list[int]:
    valid_ints: list[int] = []

    for arg in args[1:]:
        try:
            valid_ints = valid_ints + [int(arg)]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    return valid_ints


def display_scores_info(scores: list[int]) -> None:
    counter: int = 0

    print("Scores processed: ", end="")
    print("[", end="")
    for score in scores:
        if counter < len(scores) - 1:
            print(f"{score},", end=" ")
        else:
            print(f"{score}", end="")
        counter += 1
    print("]")

    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


def ft_score_analytics(args: list[str]) -> None:
    scores: list[int] = []

    print("=== Player Score Analytics ===")
    scores = parse_ints(args)

    if not scores:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        display_scores_info(scores)


def main() -> None:
    args: list[str] = sys.argv
    ft_score_analytics(args)


if __name__ == "__main__":
    main()

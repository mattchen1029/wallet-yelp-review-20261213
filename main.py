"""A worn-out wallet leaves its owner a one-line Yelp review."""

import os

ENTRY = (
    "★☆☆☆☆ Would not recommend: he drains me for a $14.99 meditation app "
    "unopened since March and $38 gas-station sushi at 2 a.m., then tips "
    "me in expired coupons. Would not return—he sits on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

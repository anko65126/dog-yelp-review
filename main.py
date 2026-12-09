"""One dog, one review, five stars."""

SUBJECT = "The dropped cheese under the fridge"
VERDICT = (
    "aged 3 days, 2 inches past my paw, still "
    "the best restaurant in this house"
)
CLOSER = "Smells like victory. I guard it nightly. The vacuum fears me now."


def compose_review():
    stars = "\u2605" * 5
    return f"{stars} {SUBJECT}: {VERDICT}. {CLOSER}"


def emit(text):
    assert 1 <= len(text) <= 200, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    emit(compose_review())

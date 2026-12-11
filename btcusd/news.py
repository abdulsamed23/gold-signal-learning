from datetime import date

# Add big news dates here, like FOMC or US jobs report.
# Format: "2026-12-10"
BLOCKED_DATES = set()


def is_news_blocked(day=None):
    if day is None:
        day = date.today()

    # BTCUSD trades every day. No weekend block.
    if str(day) in BLOCKED_DATES:
        return True, "Big news day. No new trade."

    return False, "No news block."


if __name__ == "__main__":
    blocked, reason = is_news_blocked()
    print(f"Blocked: {blocked}")
    print(reason)

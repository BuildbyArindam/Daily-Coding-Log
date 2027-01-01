"""
Problem:    Resolution Streak
Platform:   FreeCodeCamp (Daily Coding Challenge)
Link:       https://www.freecodecamp.org/learn/daily-coding-challenge/01-01
Date:       2027-01-01
Difficulty: Easy
Topics:     Arrays, Iteration, String Formatting

Approach:
    Each day is a (steps, screen_time, pages) entry. A day meets the goals if
    steps >= 10000, screen time <= 120 and pages >= 5. Map every day to a
    True/False result. If every day passes, the resolution is on track for
    all days. Otherwise the first False index is the length of the unbroken
    streak, and the failing day is that index + 1.

Complexity:
    Time:  O(n), one pass to build results, then index/membership scans
    Space: O(n) for the results list
"""


# ---------------------------------------------- Solution ------------------------------------------------


def resolution_streak(days):
    MIN_STEPS, MAX_SCREEN, MIN_PAGES = 10000, 120, 5
    def met_goals(entry):
        steps, screen, pages = entry
        return (
            pages >= MIN_PAGES
            and screen <= MAX_SCREEN
            and steps >= MIN_STEPS
        )
    results = [met_goals(entry) for entry in days]
    if False not in results:
        return f"Resolution on track: {len(results)} day streak."
    streak = results.index(False)
    return f"Resolution failed on day {streak + 1}: {streak} day streak."

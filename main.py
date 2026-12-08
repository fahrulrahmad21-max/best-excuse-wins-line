"""Best Excuse Wins - writes the funniest excuse for missing a deadline."""

LINE = "The deadline died because my laptop froze, my Wi-Fi eloped with the neighbour's router, and my charger filed for divorce."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

timing = {

    "intro": "2:47",
    "me": "1:27",
    "web 2 arch": "2:35",
    "career": "1:30",
    "alpine and htmx": "4:48",
    "winning": "1:40",
}


if __name__ == "__main__":
    # Calculate total time
    total_seconds = 0
    for section, time_str in timing.items():
        minutes, seconds = map(int, time_str.split(":"))
        total_seconds += minutes * 60 + seconds

    # Convert back to MM:SS format
    total_minutes = total_seconds // 60
    remaining_seconds = total_seconds % 60
    print(f"Total time: {total_minutes}:{remaining_seconds:02d}")

#Personal learning tracker-Neplog project
import csv
import sys
from datetime import date

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--reset":
        reset_data()
        return


    topic = input("What did you study? ")
    minutes = int(input("How many minutes? "))
    add_session(topic, minutes)

    sessions = load_sessions()
    if len(sessions) % 30 == 0:
        summary = get_summary(sessions)
        print("=== MONTHLY RECAP ===")
        print(summary)
        save_recap("=== MONTHLY RECAP ===\n" + summary)
    elif len(sessions) % 10 == 0:
        summary = get_summary(sessions[-10:])
        print("--- 10-Session Recap ---")
        print(summary)
        save_recap("--- 10-Session Recap ---\n" + summary)
    else:
        print("Session saved!")


def validate_session(topic, minutes):
    if not topic.strip():
        return False
    if not any(char.isalpha() for char in topic):
        return False
    if not isinstance(minutes, (int, float)):
        return False
    if minutes <= 0:
        return False
    return True


def add_session(topic, minutes, filename="sessions.csv"):
    if not validate_session(topic, minutes):
        raise ValueError("Invalid session data")

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([topic, minutes, date.today()])


def load_sessions(filename="sessions.csv"):
    sessions = []
    with open(filename, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            sessions.append({"topic": row[0], "minutes": int(row[1]), "date": row[2]})
    return sessions


def get_topic_stats(sessions):
    stats = {}
    for session in sessions:
        topic = session["topic"]
        stats[topic] = stats.get(topic, 0) + session["minutes"]
    return stats


def get_summary(sessions, goal_minutes=30):
    total_minutes = sum(session["minutes"] for session in sessions)
    average = total_minutes / len(sessions)
    stats = get_topic_stats(sessions)

    lines = []
    for topic, minutes in stats.items():
        lines.append(f"{topic}: {minutes} minutes")

    lines.append(f"Total sessions: {len(sessions)}")
    lines.append(f"Total time: {total_minutes} minutes")
    lines.append(f"Average per session: {average:.1f} minutes")

    if average < goal_minutes:
        lines.append(f"Your average is below {goal_minutes} min — try pushing a bit more!")
        lines.append(f"Hmm, you need to push!")
    else:
        lines.append(f"Great consistency! You're averaging {goal_minutes}+ min per session.")
        lines.append(f"You are doing great!")

    return "\n".join(lines)


def save_recap(summary, filename="recap.txt"):
    with open(filename, "a") as file:
        file.write(summary + "\n\n")

def reset_data():
    confirm = input("Are you sure? This will delete all your sessions and recaps. Type YES to confirm: ")
    if confirm == "YES" or "yes":
        open("sessions.csv", "w").close()
        open("recap.txt", "w").close()
        print("All data has been reset.")
    else:
        print("Reset cancelled. Your data is safe.")


if __name__ == "__main__":
    main()

**NepLog - Personal Learning Tracker**

**Description**:
NepLog is a command-line personal learning tracker built for students who want to stay consistent with their studies. The idea is simple: every day after studying, you log what topic you studied and for how many minutes. NepLog saves that entry and over time builds up a record of your learning journey.

I built NepLog because as a self-directed learner, I found it hard to see my own progress. When you're learning something new every day — like JavaScript, Python, or any other subject — it's easy to feel like you're not improving. Having a record of your sessions changes that. You can look back and see "I've spent 4 hours on JavaScript this month" — and that's motivating. NepLog exists to give students that visibility into their own growth.

Project Files
project.py is the main driver of the program. It contains the main() function as well as all the core functions that power NepLog — validating user input, saving study sessions to a CSV file, loading sessions back, calculating topic statistics, generating recap summaries, saving recaps to a text file, and handling data resets. Every feature of NepLog lives in this file.

test_project.py is the testing file. It uses pytest to automatically test three core functions from project.py — validate_session, get_topic_stats, and get_summary — to make sure they behave correctly under different inputs, including edge cases like empty topics, negative minutes, and non-numeric values.

requirements.txt lists any external libraries the project depends on. NepLog only uses Python's built-in libraries (csv, sys, and datetime), so this file is intentionally empty — no additional installation is needed beyond Python itself.
---
How It Works
NepLog is designed to be used daily. Each time a student runs python project.py, they are asked two simple questions — what topic they studied and for how many minutes. NepLog then validates the input (rejecting empty topics, numeric-only topics like "123", negative minutes, or non-numeric values) and saves the entry to a file called sessions.csv, which acts as a permanent growing record of all study sessions.

Every 10th session, NepLog automatically displays a 10-Session Recap — a summary of just the most recent 10 sessions, showing how many minutes were spent on each topic, the total time studied, the average minutes per session, and a motivational message based on whether the student is hitting the 30-minute per session goal. This recap is also saved to a file called recap.txt so the student can look back at it anytime.

Every 30th session, instead of a 10-session recap, NepLog displays a Monthly Recap — a bigger, cumulative summary covering all sessions logged so far. This gives the student a broader view of their entire learning journey — which topics they've invested the most time in, their overall consistency, and how their average study time compares to their goal.

If a student ever wants to start fresh, they can run python project.py --reset, which asks for confirmation before wiping all data from both sessions.csv and recap.txt.
---
**Design Decisions**
Several intentional choices were made while building NepLog.

The reset feature requires typing YES in all uppercase rather than a simple y or yes. This was a deliberate decision because resetting deletes all study data permanently — there is no way to recover it afterward. Requiring uppercase YES forces the student to be deliberate and conscious about what they are doing, making an accidental reset much less likely. If the student types anything other than exactly YES — including yes, y, or just pressing Enter — the data stays safe.

The 10-session recap shows only the most recent 10 sessions rather than all sessions combined. This was a conscious choice because showing cumulative all-time data every 10 sessions would make the recap less meaningful over time. By focusing on the last 10 sessions specifically, each recap gives a fresh, honest picture of how the student has been doing recently, not just overall. The monthly recap (every 30 sessions) is where the full cumulative picture is shown, giving both views their own place.

Validation is performed inside add_session() itself, not just in main(). This is because add_session() could theoretically be called from anywhere — not just through main(). By validating inside the function, the data is protected regardless of how or where the function is called.

Log a session: python project.py
Reset all data: python project.py --reset
Run tests: pytest test_project.py

from project import validate_session, get_topic_stats, get_summary


def test_validate_session():
    assert validate_session("JavaScript", 30) == True
    assert validate_session("", 30) == False
    assert validate_session("Python", -10) == False
    assert validate_session("Python", "thirty") == False
    assert validate_session("87", 30) == False


def test_get_topic_stats():
    sessions = [
        {"topic": "JavaScript", "minutes": 30, "date": "2026-06-01"},
        {"topic": "Python", "minutes": 20, "date": "2026-06-02"},
        {"topic": "JavaScript", "minutes": 15, "date": "2026-06-03"},
    ]
    assert get_topic_stats(sessions) == {"JavaScript": 45, "Python": 20}


def test_get_summary():
    sessions = [
        {"topic": "JavaScript", "minutes": 30, "date": "2026-06-01"},
        {"topic": "Python", "minutes": 20, "date": "2026-06-02"},
    ]
    summary = get_summary(sessions)
    assert "Total sessions: 2" in summary
    assert "Total time: 50 minutes" in summary
    assert "Average per session: 25.0 minutes" in summary

def test_get_topic_stats():
    sessions = [
        {"topic": "JavaScript", "minutes": 30, "date": "2026-06-01"},
        {"topic": "Python", "minutes": 20, "date": "2026-06-02"},
        {"topic": "JavaScript", "minutes": 15, "date": "2026-06-03"},
    ]
    assert get_topic_stats(sessions) == {"JavaScript": 45, "Python": 20}


def test_get_summary():
    sessions = [
        {"topic": "JavaScript", "minutes": 30, "date": "2026-06-01"},
        {"topic": "Python", "minutes": 20, "date": "2026-06-02"},
    ]
    summary = get_summary(sessions)
    assert "Total sessions: 2" in summary
    assert "Total time: 50 minutes" in summary
    assert "Average per session: 25.0 minutes" in summary

def test_validate_session():
    assert validate_session("JavaScript", 30) == True
    assert validate_session("", 30) == False
    assert validate_session("Python", -10) == False
    assert validate_session("Python", "thirty") == False
    assert validate_session("87", 30) == False

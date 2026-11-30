# WordWeave analytics

A Looker Studio dashboard for WordWeave game progress.

## Data

`make_sample.py` generates `wordweave_progress_SAMPLE.csv`: made-up data for
25 players over five weeks. One row is one level attempt.

Columns: timestamp, player_id, language, level_id, difficulty, completed,
score, duration_seconds, hints_used.

Run: `python3 make_sample.py`

## Dashboard

Import the CSV into Google Sheets and connect it to Looker Studio.

- Players, attempts and completion rate
- Completed vs not completed attempts
- Planned: attempts per day, completion by difficulty, players by language,
  hardest levels

## Note

The data is sample data. WordWeave does not send real events yet.

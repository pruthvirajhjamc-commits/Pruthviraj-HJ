import datetime

class StudyPlanner:
    def __init__(self):
        self.schedule = {}

    def add_subject(self, subject, hours_per_week):
        self.schedule[subject] = {
            'hours_per_week': hours_per_week,
            'completed_hours': 0,
            'sessions': []
        }

    def log_session(self, subject, hours, notes=""):
        if subject in self.schedule:
            self.schedule[subject]['completed_hours'] += hours
            self.schedule[subject]['sessions'].append({
                'date': datetime.date.today(),
                'hours': hours,
                'notes': notes
            })
        else:
            print(f"Subject '{subject}' not found in planner.")

    def show_progress(self):
        print("\n📊 Study Progress:")
        for subject, data in self.schedule.items():
            print(f"- {subject}: {data['completed_hours']} / {data['hours_per_week']} hours completed this week")

    def show_sessions(self, subject):
        if subject in self.schedule:
            print(f"\n📚 Sessions for {subject}:")
            for session in self.schedule[subject]['sessions']:
                print(f"  {session['date']}: {session['hours']} hrs - {session['notes']}")
        else:
            print(f"Subject '{subject}' not found.")

# Example usage
planner = StudyPlanner()
planner.add_subject("Math", 5)
planner.add_subject("Science", 3)

planner.log_session("Math", 2, "Practiced algebra")
planner.log_session("Science", 1.5, "Read about photosynthesis")

planner.show_progress()
planner.show_sessions("Math")

import pandas as pd
import random
from faker import Faker

fake = Faker()

departments = ['CS', 'IT', 'ECE', 'ME', 'Civil']
events = [
    ('E01', 'Hackathon'),
    ('E02', 'Workshop'),
    ('E03', 'Seminar'),
    ('E04', 'Tech Talk'),
    ('E05', 'Coding Contest')
]

data = []

for i in range(1000):  # change to 2000 if needed
    student_id = random.randint(100, 999)
    name = fake.name()
    department = random.choice(departments)
    event_id, event_name = random.choice(events)
    date = fake.date_between(start_date='-10d', end_date='today')
    registration_time = fake.time()

    data.append([
        student_id, name, department,
        event_id, event_name,
        date, registration_time
    ])

df = pd.DataFrame(data, columns=[
    "student_id", "name", "department",
    "event_id", "event_name",
    "date", "registration_time"
])

# Add some missing values intentionally
df.loc[random.sample(range(len(df)), 20), 'department'] = None

# Save
df.to_csv("../data/raw/events.csv", index=False)

print("Dataset generated successfully!")
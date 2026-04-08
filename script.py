from collections import Counter
from osxphotos import PhotosDB
import pandas as pd

db = PhotosDB()                         # opens your current Photos library
rows = []

# list all people (face names) in the library
for person in db.persons:
    name = person.name
    # fetch all photos where this person appears
    for p in db.photos(person=name):
        if p.date:                      # p.date is the photo's datetime
            rows.append({"person": name, "date": p.date})

# build a per-month count; swap to 'W' for weekly, 'D' for daily
df = pd.DataFrame(rows)
df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
counts = df.groupby(["person", "month"]).size().reset_index(name="count")
print(counts.head())
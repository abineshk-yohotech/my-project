# Day 2 - Task 1 : playing with txt, csv and json files
# name  : <Abinesh K>

import csv
import json

NAMES_FILE = "names.txt"
CSV_FILE = "students.csv"
JSON_FILE = "students.json"

# the five students from the question, with my own marks
# (Karthik is exactly 60 on purpose - "above 60" should NOT include him)
class_list = [
    ("Arun", 45),
    ("Priya", 58),
    ("Rahul", 72),
    ("Divya", 88),
    ("Karthik", 60),
]


def save_names():
    # one name per line, so I add \n myself - write() doesn't do it
    with open(NAMES_FILE, "w") as fh:
        for name, _ in class_list:
            fh.write(name + "\n")


def show_names():
    with open(NAMES_FILE, "r") as fh:
        lines = fh.readlines()
    for i in range(len(lines)):
        print(f"{i + 1}. {lines[i].strip()}")


def save_csv():
    # newline="" -> otherwise Windows puts an empty line between rows
    with open(CSV_FILE, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["name", "marks"])
        for name, marks in class_list:
            wr.writerow([name, marks])


def show_above(limit):
    found = []
    with open(CSV_FILE, "r") as fh:
        for rec in csv.DictReader(fh):
            # csv hands back text only, so marks needs int() before comparing
            if int(rec["marks"]) > limit:
                found.append(rec["name"] + " " + rec["marks"])
    print(f"Above {limit}:", " | ".join(found))


def save_json():
    as_dicts = [{"name": n, "marks": m} for n, m in class_list]
    with open(JSON_FILE, "w") as fh:
        json.dump(as_dicts, fh, indent=2)

    with open(JSON_FILE, "r") as fh:
        back = json.load(fh)
    print("read back from json:", back)


def open_missing(filename):
    try:
        with open(filename, "r") as fh:
            print(fh.read())
    except FileNotFoundError:
        print(f"{filename} -> File not found")


# ---- run everything ----
save_names()
show_names()
save_csv()
show_above(60)
save_json()
open_missing("missing.txt")
# file_handler.py
from student import students

def save_to_file(filename="students.txt"):
    with open(filename, "w") as f:
        for s in students:
            data = f"{s['roll']},{s['name']},{s['marks'][0]},{s['marks'][1]},{s['marks'][2]}\n"
            f.write(data)
    print("\n Data saved successfully!\n")

def load_from_file(filename="students.txt"):
    try:
        with open(filename, "r") as f:
            for line in f:
                roll, name, m1, m2, m3 = line.strip().split(",")
                students.append({
                    "name": name,
                    "roll": roll,
                    "marks": [float(m1), float(m2), float(m3)]
                })
        print("\n Data loaded successfully!\n")
    except FileNotFoundError:
        print("\n No saved data found.\n")

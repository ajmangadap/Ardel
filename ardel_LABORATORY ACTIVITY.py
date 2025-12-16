import re

# ============================================================
# PART 1 — REGULAR EXPRESSION TASKS
# ============================================================

# Task 1: Extract student data using regex with named groups
student_pattern = re.compile(
    r"ID:\s*(?P<id>\d{4}-\d{3})\s*\|\s*"
    r"Name:\s*(?P<name>[A-Za-z ]+)\s*\|\s*"
    r"Email:\s*(?P<email>[^\s|]+)\s*\|\s*"
    r"Age:\s*(?P<age>\d+)"
)

# Task 2: Validate Email Format
def valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, email) is not None

# Task 3: Mask email username
def mask_email(email):
    return re.sub(r"^[^@]+", "*****", email)

# Task 4: Find all words in a name
def extract_name_words(name):
    return re.findall(r"[A-Za-z]+", name)


# ============================================================
# PART 2 — PYTHON OOP TASKS
# ============================================================

# Task 5 & 6: Student Class with Encapsulation
class Student:
    def __init__(self, student_id, name, email, age):
        self.student_id = student_id
        self.name = name
        self.__email = email
        self.__age = age

    # Getter
    def get_email(self):
        return self.__email

    def get_age(self):
        return self.__age

    # Setter with regex validation
    def set_email(self, new_email):
        if valid_email(new_email):
            self.__email = new_email
        else:
            raise ValueError("Invalid email format")

    # Print student details
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.__age}")


# Task 8: Inheritance — Scholar subclass
class Scholar(Student):
    def __init__(self, student_id, name, email, age, scholarship_type):
        super().__init__(student_id, name, email, age)
        self.scholarship_type = scholarship_type

    def display_scholar_info(self):
        super().display_info()
        print(f"Scholarship: {self.scholarship_type}")


# ============================================================
# PART 3 — INTEGRATION TASK (FINAL OUTPUT)
# ============================================================

def process_student(raw):
    match = student_pattern.search(raw)

    if not match:
        raise ValueError("Invalid student format")

    student_id = match.group("id")
    name = match.group("name")
    email = match.group("email")
    age = int(match.group("age"))

    # Validate fields
    if not valid_email(email):
        raise ValueError(f"Invalid email: {email}")

    if not re.fullmatch(r"\d{4}-\d{3}", student_id):
        raise ValueError(f"Invalid ID format: {student_id}")

    if not re.fullmatch(r"[A-Za-z ]+", name):
        raise ValueError(f"Invalid name: {name}")

    return student_id, name, email, age


# Main system
students_raw = [
    "ID: 2025-001 | Name: Juan Dela Cruz | Email: juan.cruz@example.com | Age: 20",
    "ID: 2025-002 | Name: Maria Santos | Email: maria.santos@school.edu | Age: 21"
]

student_records = []  # Task 7

# Creating objects
for idx, raw in enumerate(students_raw):
    student_id, name, email, age = process_student(raw)

    # Example condition: second student is a Scholar
    if idx == 1:
        student_obj = Scholar(student_id, name, email, age, "Academic")
    else:
        student_obj = Student(student_id, name, email, age)

    student_records.append(student_obj)


# FINAL OUTPUT
print("\n===== STUDENT INFORMATION SYSTEM OUTPUT =====\n")
for s in student_records:
    if isinstance(s, Scholar):
        s.display_scholar_info()
    else:
        s.display_info()
    print("-" * 30)

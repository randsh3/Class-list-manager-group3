# Class List Manager - Group 3
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====

# Written by: Rand Alshathri (Task 2)
# Checks whether a name exists in the list
def search_name(names, name):
    for student in names:
        if student.lower() == name.lower():
            return True
    return False


# Written by: Retaj Alnujaim (Task 8)
# Removes duplicate names from the list
def remove_duplicates(names):
    unique_names = []
    for name in names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names


# Written by: Leena Alrasheed (Task 5)
# Finds all names that start with a given letter. Accepts both uppercase and lowercase letters.
def names_starting_with(names, letter):
    matching_names = []
    for name in names:
        if name.lower().startswith(letter.lower()):
            matching_names.append(name)
    return matching_names


# Written by: Jori Alsadoon (Task 6)
# Converts all names to uppercase
def to_upper(names):
    upper_names = []
    for name in names:
        upper_names.append(name.upper())
    return upper_names


def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Is Noura in the list?", search_name(names, "Noura"))
    print("Unique names:", remove_duplicates(names))
    print("Uppercase names:", to_upper(names))
    print("Names starting with L:", names_starting_with(names, "L"))


main()

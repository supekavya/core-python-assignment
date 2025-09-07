def calculate_average(marks):
    return round(sum(marks) / len(marks), 2) if marks else 0

def performance_tracker(students):
    averages = {name: calculate_average(scores) for name, scores in students.items()}
    top_student = max(averages, key=averages.get)
    return averages, top_student


if __name__ == "__main__":
    students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
    averages, top_student = performance_tracker(students)
    print("Average Marks:", averages)
    print("Top Performer:", top_student)

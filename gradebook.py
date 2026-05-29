'''
Jake Haslam
IS 303 - A05

Grade Book System
This program models a student grade book tracking individual assignments and calculating overall course performance metrics.

Inputs:
- Assignment names, points earned, and points possible (hardcoded in main flow)

Processes:
- Assignment class: stores individual task data, calculates percentages
- GradeBook class: tracks assignment objects, handles average calculations,
  finds top performance, and resolves final letter grades

Outputs:
- Full grade report layout, average metrics, and letter grade indicators
'''

class Assignment:
    def __init__(self, name, points_earned, points_possible):
        self.name = name
        self.points_earned = points_earned
        self.points_possible = points_possible

    def get_percentage(self):
        if self.points_possible == 0:
            return 0.0
        return (self.points_earned / self.points_possible) * 100

    def __str__(self):
        return f"{self.name}: {self.points_earned}/{self.points_possible} ({self.get_percentage():.1f}%)"


class GradeBook:
    def __init__(self, student_name):
        self.student_name = student_name
        self.assignments = []  # Composition

    def add_assignment(self, assignment):
        self.assignments.append(assignment)

    def calculate_average(self):
        if not self.assignments:
            return 0.0
        total_earned = sum(asn.points_earned for asn in self.assignments)
        total_possible = sum(asn.points_possible for asn in self.assignments)
        if total_possible == 0:
            return 0.0
        return (total_earned / total_possible) * 100

    def get_highest_assignment(self):
        if not self.assignments:
            return None
        highest = self.assignments[0]
        for asn in self.assignments:
            if asn.get_percentage() > highest.get_percentage():
                highest = asn
        return highest

    def get_letter_grade(self):
        avg = self.calculate_average()
        if avg >= 93: return "A"
        elif avg >= 90: return "A-"
        elif avg >= 87: return "B+"
        elif avg >= 83: return "B"
        elif avg >= 80: return "B-"
        elif avg >= 77: return "C+"
        elif avg >= 73: return "C"
        elif avg >= 70: return "C-"
        else: return "F"

    def __str__(self):
        print("-"* 50)
        header = f"--- Grade Report for {self.student_name} ---"
        return header + "".join(f"\n  - {asn}" for asn in self.assignments)



# --- Main Flow ---

if __name__ == "__main__":
    # 1. Create the container instance
    gradebook = GradeBook("Jake Haslam")

    # 2. Instantiate and add individual Assignment objects (Composition)
    gradebook.add_assignment(Assignment("Intro to Mechanical Engineering", 10, 10))
    gradebook.add_assignment(Assignment("Midterm 1", 92, 100))
    gradebook.add_assignment(Assignment("Reading Quiz", 24, 25))
    gradebook.add_assignment(Assignment("Final Exam", 85, 100))

    # 3. Print the complete initial grade book layout
    print(gradebook)

    # 4. Calculate and display overall average and letter grade
    final_avg = gradebook.calculate_average()
    print(f"\nOverall Course Average: {final_avg:.1f}%")
    print(f"Current Letter Grade: {gradebook.get_letter_grade()}")

    # 5. Find and display the highest scoring assignment
    top_assignment = gradebook.get_highest_assignment()
    if top_assignment:
        print(f"\nHighest Scoring Assignment: {top_assignment.name} ({top_assignment.get_percentage():.1f}%)")
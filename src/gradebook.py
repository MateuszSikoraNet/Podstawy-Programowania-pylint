import math
from typing import Optional

allowed_grades = (2.0, 3.0, 3.5, 4.0, 4.5, 5.0)
passing_grade = 3.0


class Gradebook(object):

    def __init__(self, student_name: str) -> None:
        if len(student_name.strip()) == 0:
            raise ValueError("Student name must not be empty.")
        self.student_name = student_name
        self._grades: dict[str, list[float]] = {}

    def add_grade(self, subject: str, grade: float) -> None:
        """Add a grade. Only the grades from ALLOWED_GRADES are accepted."""
        if grade in allowed_grades:
            if subject in self._grades.keys():
                self._grades[subject].append(grade)
            else:
                self._grades[subject] = [grade]
        else:
            raise ValueError("Grade %s is not allowed." % grade)

    def subjects(self) -> list[str]:
        return sorted([subject for subject in self._grades])

    def grades_for(self, subject: str) -> list[float]:
        """Return a copy of the grades of the subject."""
        if subject in self._grades:
            return list(self._grades[subject])
        else:
            return []

    def average(self, subject: Optional[str] = None) -> Optional[float]:
        """Return the average of one subject, or of all grades if no subject.

        Return None when there are no grades to average.
        """
        if subject == None:
            grades = []
            for key in self._grades:
                grades += self._grades[key]
        else:
            grades = self.grades_for(subject)
        if len(grades) > 0:
            sum = 0.0
            for i in range(len(grades)):
                sum += grades[i]
            return sum / len(grades)

    def has_passed(self, subject: str) -> bool:
        subject_average = self.average(subject)
        if subject_average != None and subject_average >= passing_grade:
            return True
        else:
            return False

    def best_subject(self) -> Optional[str]:
        """Return the subject with the highest average.

        On a tie return the first one alphabetically. None if no grades.
        """
        best = None
        best_average = 0.0
        for subject in self.subjects():
            subject_average = self.average(subject)
            if subject_average is not None:
                if subject_average > best_average:
                    best = subject
                    best_average = subject_average
        return best

    def summary(self) -> str:
        """Return a report: the name, every subject average and the overall."""
        lines = ["Student: " + self.student_name]
        for subject in self.subjects():
            lines.append("{}: {:.2f}".format(subject, self.average(subject)))
        overall = self.average()
        if overall == None:
            lines.append("Overall: -")
        else:
            lines.append("Overall: %.2f" % overall)
        return "\n".join(lines)

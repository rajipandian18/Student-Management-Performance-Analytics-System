import pandas as pd
from database import view_students


def calculate_analytics():

    records = view_students()

    if not records:
        return None

    df = pd.DataFrame(
        records,
        columns=["ID", "Name", "Age", "Department", "Marks"]
    )

    # Automatic Grade Calculation
    def calculate_grade(marks):

        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        else:
            return "F"

    df["Grade"] = df["Marks"].apply(calculate_grade)

    total_students = len(df)
    average_marks = df["Marks"].mean()
    highest_marks = df["Marks"].max()
    lowest_marks = df["Marks"].min()

    topper = df.loc[df["Marks"].idxmax(), "Name"]

    return {
        "total_students": total_students,
        "average_marks": round(average_marks, 2),
        "highest_marks": highest_marks,
        "lowest_marks": lowest_marks,
        "topper": topper
    }
import os
import matplotlib.pyplot as plt


def generate_performance_chart():

    records = view_students()

    if not records:
        return

    names = [student[1] for student in records]
    marks = [student[4] for student in records]

    plt.figure(figsize=(8, 5))

    plt.bar(names, marks)

    plt.title("Student Performance Analysis")
    plt.xlabel("Student Names")
    plt.ylabel("Marks")

    plt.ylim(0, 100)

    plt.tight_layout()

    image_folder = os.path.join(
        os.path.dirname(__file__),
        "static",
        "images"
    )

    os.makedirs(image_folder, exist_ok=True)

    image_path = os.path.join(
        image_folder,
        "performance_chart.png"
    )

    plt.savefig(image_path)

    plt.close()

    print("Performance chart generated successfully!")

def calculate_department_analytics():

    records = view_students()

    if not records:
        return []

    df = pd.DataFrame(
        records,
        columns=["ID", "Name", "Age", "Department", "Marks"]
    )

    department_data = df.groupby("Department").agg(
        total_students=("ID", "count"),
        average_marks=("Marks", "mean"),
        highest_marks=("Marks", "max")
    ).reset_index()

    department_data["average_marks"] = (
        department_data["average_marks"].round(2)
    )

    return department_data.to_dict(orient="records")
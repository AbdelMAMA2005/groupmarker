import flet as ft
from scipy.spatial.distance import cdist
import pickle
import numpy as np
def main(page: ft.Page):
    students_info = []
    id_name = {}
    current_student = [0]
    # Widgets
    number_of_students = ft.TextField(
        keyboard_type=ft.KeyboardType.NUMBER,
        label='Number of Students',
    )
    student_label = ft.Text(
        value="Enter information for Student N°1",
        size=20,
        color='blue',
    )
    # Fields for student information
    name = ft.TextField(label="Name")
    sex = ft.Dropdown(
        label="Sex",
        options=[
            ft.dropdown.Option("-1", "Female"),
            ft.dropdown.Option("1", "Male"),
        ],
    )
    age = ft.TextField(label="Age", keyboard_type=ft.KeyboardType.NUMBER)
    address = ft.Dropdown(
        label="Address",
        options=[
            ft.dropdown.Option("-1", "Urban"),
            ft.dropdown.Option("1", "Rural"),
        ],
    )
    traveltime = ft.Dropdown(
        label="Travel Time",
        options=[
            ft.dropdown.Option("1", "Less than 15 min"),
            ft.dropdown.Option("2", "15 to 30 min"),
            ft.dropdown.Option("3", "30 to 1 hour"),
            ft.dropdown.Option("4", "More than 1 hour"),
        ],
    )
    studytime = ft.Dropdown(
        label="Study Time",
        options=[
            ft.dropdown.Option("1", "Less than 2 hours"),
            ft.dropdown.Option("2", "2 to 5 hours"),
            ft.dropdown.Option("3", "5 to 10 hours"),
            ft.dropdown.Option("4", "More than 10 hours"),
        ],
    )
    failures = ft.Dropdown(
        label="Failures",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(5)],
    )
    activity_extra_school = ft.Dropdown(
        label="Extra-curricular Activities",
        options=[
            ft.dropdown.Option("1", "Yes"),
            ft.dropdown.Option("-1", "No"),
        ],
    )
    internet = ft.Dropdown(
        label="Internet Access",
        options=[
            ft.dropdown.Option("1", "Yes"),
            ft.dropdown.Option("-1", "No"),
        ],
    )
    romantic = ft.Dropdown(
        label="Romantic Relationship",
        options=[
            ft.dropdown.Option("1", "Yes"),
            ft.dropdown.Option("-1", "No"),
        ],
    )
    family_relation = ft.Dropdown(
        label="Family Relationship Quality",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(1, 6)],
    )
    free_time = ft.Dropdown(
        label="Free Time",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(1, 6)],
    )
    going_out = ft.Dropdown(
        label="Going Out Frequency",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(1, 6)],
    )
    health = ft.Dropdown(
        label="Health",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(1, 6)],
    )
    absences = ft.TextField(label="Absences", keyboard_type=ft.KeyboardType.NUMBER)
    math_aver = ft.TextField(label="Math Average", keyboard_type=ft.KeyboardType.NUMBER)
    por_aver = ft.TextField(label="Portuguese Average", keyboard_type=ft.KeyboardType.NUMBER)
    alc = ft.Dropdown(
        label="Alcohol Consumption",
        options=[ft.dropdown.Option(str(i), str(i)) for i in range(1, 6)],
    )
    # Functions
    def reset_fields():
        """Resets all input fields to their default state."""
        for field in [
            name, sex, age, address, traveltime, studytime, failures, 
            activity_extra_school, internet, romantic, family_relation, 
            free_time, going_out, health, absences, math_aver, por_aver, alc
        ]:
            field.value = None

    def classifier(model, new_predictions):
        """Classifies students into balanced groups."""
        n = model.n_clusters
        distances = cdist(new_predictions, model.cluster_centers_)
        groups = {i: [] for i in range(n)}
        assigned = set()

        points_sorted = np.argsort(distances, axis=0)
        for cluster in range(n):
            for idx in points_sorted[:, cluster]:
                if len(groups[cluster]) < len(new_predictions) // n and idx not in assigned:
                    groups[cluster].append(idx)
                    assigned.add(idx)

        for idx in range(len(new_predictions)):
            if idx not in assigned:
                min_cluster = min(groups, key=lambda x: len(groups[x]))
                groups[min_cluster].append(idx)
                assigned.add(idx)

        return groups

    def save_student_info(e):
        """Saves the current student's information."""
        if current_student[0] < int(number_of_students.value):
            students_info.append([
                sex.value, age.value, address.value, traveltime.value, studytime.value, failures.value,
                activity_extra_school.value, internet.value, romantic.value, family_relation.value,
                free_time.value, going_out.value, health.value, absences.value, math_aver.value, por_aver.value, alc.value
            ])
            id_name[current_student[0]] = name.value
            reset_fields()
            current_student[0] += 1
            student_label.value = f"Enter information for Student N°{current_student[0] + 1}"
            page.update()

            if current_student[0] == int(number_of_students.value):
                finalize()
        else:
            finalize()

    def finalize():
        """Finalizes the input and classifies students."""
        page.clean()
        with open("student.pkl", "rb") as model_file:
            model = pickle.load(model_file)
        balanced_groups = classifier(model, np.array(students_info, dtype=float))
        result = "\n".join([f"Group {group}: {', '.join([id_name[i] for i in indices])}" 
                            for group, indices in balanced_groups.items()])
        page.add(ft.Text(value=result, size=20, color="blue"))

    def start_form(e):
        """Starts the student information input form."""
        if not number_of_students.value.isdigit() or int(number_of_students.value) <= 0:
            number_of_students.error_text = "Enter a valid number of students."
            page.update()
            return
        
        current_student[0] = 0
        students_info.clear()
        page.clean()
        page.add(
            student_label, name, sex, age, address, traveltime, studytime, failures,
            activity_extra_school, internet, romantic, family_relation, free_time, going_out,
            health, absences, math_aver, por_aver, alc,
            ft.ElevatedButton(text="Next", on_click=save_student_info)
        )

    # Main Page
    page.add(
        ft.Container(
            content=ft.Image(src='picture.png'),
            alignment=ft.alignment.center,
            bgcolor='grey'
        ),
        number_of_students,
        ft.ElevatedButton(text="Start", on_click=start_form)
    )
    page.scroll = True
ft.app(target=main)
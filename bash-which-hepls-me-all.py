import flet as ft

def main(page: ft.Page):
    students_info={}
    id_student=[0]
    number_of_student = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, label='Number of Students')
    #Informations
    text=ft.Text(value=f"Information about the student N: {id_student[0]+1}",size=20,color='blue')
    name=ft.TextField(label='Name')
    age=ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, label='Age')
    validate=ft.ElevatedButton(text='Next',on_click=lambda e:get_student_info(e,id_student[0]))
    def get_student_info(e,id):
        if id< int(number_of_student.value):
            students_info[id]=[name.value,age.value]
            id_student[0]+=1
            text.value=f"Information about the student N: {id_student[0]+1}"
            page.update()
        # else:
        #     page.clean()
        #     page.add(
                
        #     )
    def create_form(e):
        page.clean()
        page.add(text,name,age,validate)     
    page.add(
        number_of_student,
        ft.ElevatedButton(text='Start', on_click=lambda e:create_form(e)),
    )
    page.scroll=True
ft.app(target=main)
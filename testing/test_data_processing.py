from lib.data_processing import format_student_data, display_students, get_student_dict

def test_format_student_data():
    student = (101, "Alice Johnson", "Computer Science")
    expected_output = "ID: 101 | Name: Alice Johnson | Major: Computer Science"
    assert format_student_data(student) == expected_output

def test_display_students(capsys):
    students = [
        (101, "Alice Johnson", "Computer Science"),
        (102, "Bob Smith", "Mathematics"),
    ]
    display_students(students)
    captured = capsys.readouterr()
    assert "Alice Johnson" in captured.out
    assert "Bob Smith" in captured.out

def test_get_student_dict():
    students = [
        (101, "Alice Johnson", "Computer Science"),
        (102, "Bob Smith", "Mathematics"),
    ]
    student_dict = get_student_dict(students)
    assert student_dict[101] == "Alice Johnson"
    assert student_dict[102] == "Bob Smith"
    assert len(student_dict) == 2


"""find_student için birim testleri."""

from copy import deepcopy

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_student_returns_ada_deniz():
    result = find_student(STUDENTS, "20260001")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz"
    }


def test_s3_find_student_returns_ege_kaya():
    result = find_student(STUDENTS, "20260002")

    assert result == {
        "student_no": "20260002",
        "full_name": "Ege Kaya"
    }


def test_s4_find_student_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_find_student_partial_number_returns_none():
    assert find_student(STUDENTS, "2026") is None


def test_s6_find_student_empty_string_returns_none():
    assert find_student(STUDENTS, "") is None


# S8 - Source data and order must not change


def test_s8_search_does_not_modify_source_data():
    original_students = deepcopy(STUDENTS)

    find_student(STUDENTS, "20260001")

    assert STUDENTS == original_students


def test_s8_search_does_not_change_student_order():
    original_order = list(STUDENTS)

    find_student(STUDENTS, "20260002")

    assert len(STUDENTS) == len(original_order)

    for current, original in zip(STUDENTS, original_order):
        assert current is original


def test_s8_repeated_search_returns_same_result():
    for student in STUDENTS:
        student_no = student["student_no"]

        first_result = find_student(STUDENTS, student_no)
        second_result = find_student(STUDENTS, student_no)

        assert first_result == second_result
        assert first_result == student


def test_s8_search_does_not_modify_data_after_multiple_queries():
    original_students = deepcopy(STUDENTS)

    find_student(STUDENTS, "20260001")
    find_student(STUDENTS, "20260002")
    find_student(STUDENTS, "99999999")
    find_student(STUDENTS, "20260001")

    assert STUDENTS == original_students

def test_e1_find_student_trims_outer_whitespace():
    result = find_student(STUDENTS, " 20260001 ")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz"
    }


def test_e1_find_student_whitespace_only_returns_none():
    assert find_student(STUDENTS, "   ") is None

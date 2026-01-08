from js import document

def get_grade(id):
    value = document.getElementById(id).value
    return float(value) if value.strip() != "" else 0.0

def calculate_gwa(event=None):
    first_name = document.getElementById("Firstname").value
    last_name = document.getElementById("Lastname").value

    science_grade = get_grade("science")
    filipino_grade = get_grade("filipino")
    math_grade = get_grade("math")
    pe_grade = get_grade("pe")
    english_grade = get_grade("english")
    ict_grade = get_grade("ict")

    grades = [
        science_grade,
        filipino_grade,
        math_grade,
        pe_grade,
        english_grade,
        ict_grade,
    ]

    grade_average = sum(grades) / len(grades)

    if grade_average >= 90:
        remark = "Excellent"
    elif grade_average >= 75:
        remark = "Good"
    else:
        remark = "Fail"

    result_text = (
        f"<span class='nameborder'>"
        f"<span class='nameinput'>Student Name:</span> "
        f"<span class='name'>{first_name} {last_name}</span>"
        f"</span>\n"
        f"<span class='output-label'>Science:</span> <span class='output-value'>{science_grade}</span>\n"
        f"<span class='output-label'>Filipino:</span> <span class='output-value'>{filipino_grade}</span>\n"
        f"<span class='output-label'>Math:</span> <span class='output-value'>{math_grade}</span>\n"
        f"<span class='output-label'>PE:</span> <span class='output-value'>{pe_grade}</span>\n"
        f"<span class='output-label'>English:</span> <span class='output-value'>{english_grade}</span>\n"
        f"<span class='output-label'>ICT:</span> <span class='output-value'>{ict_grade}</span>\n"
        f"<span class='output-label'>General Average:</span> <span class='output-value'>{grade_average:.2f}</span>\n"
        f"<span class='output-label'>Result:</span> <span class='remark'>{remark}</span>\n"
    )

    document.getElementById("result").innerHTML = result_text

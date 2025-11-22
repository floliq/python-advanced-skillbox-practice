import csv

from flask import jsonify


def get_students_csv(stream):
    students_data = []

    with stream as csvfile:
        reader = csv.DictReader(csvfile, delimiter=";")

        for row_num, row in enumerate(reader, 1):
            try:
                student_data = {
                    "name": row.get("name", "").strip(),
                    "surname": row.get("surname", "").strip(),
                    "phone": row.get("phone", "").strip(),
                    "email": row.get("email", "").strip(),
                    "average_score": float(row.get("average_score", 0)),
                    "scholarship": row.get("scholarship", "").lower() == "true",
                }

                if not all(
                    [
                        student_data["name"],
                        student_data["surname"],
                        student_data["phone"],
                        student_data["email"],
                        student_data["average_score"],
                        student_data["scholarship"],
                    ]
                ):
                    return (
                        jsonify(
                            {
                                "error": f"Обязательные поля отсутствуют в строке {row_num}"
                            }
                        ),
                        400,
                    )

                students_data.append(student_data)

            except ValueError as e:
                return (
                    jsonify(
                        {
                            "error": f"Ошибка преобразования данных в строке {row_num}: {str(e)}"
                        }
                    ),
                    400,
                )
            except Exception as e:
                return (
                    jsonify({"error": f"Ошибка обработки строки {row_num}: {str(e)}"}),
                    400,
                )
    return students_data

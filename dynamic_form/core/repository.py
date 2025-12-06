
import json
from django.db import connection


def save_student_entry(data_dict):
    json_data = json.dumps(data_dict)
    with connection.cursor() as cursor:
        cursor.execute("SELECT insert_student_entry_validated(%s)", [json_data])
        result = cursor.fetchone()[0] 
        return result
    


def get_all_submissions_clean():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM get_student_entries_clean()")
        rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "data": json.loads(row[1]),  
            "submitted_at": row[2]
        })

    return result



def add_form_field_repo(data):
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT add_form_field(%s, %s, %s, %s, %s, %s)",
            [
                data.get("field_label"),
                data.get("field_type"),
                data.get("required"),
                data.get("placeholder"),
                json.dumps(data.get("options")) if data.get("options") else None,
                data.get("order_index")
            ]
        )
        result = cursor.fetchone()[0]
        return result


def deactivate_field_repo(label):
    with connection.cursor() as cursor:
        cursor.execute("SELECT deactivate_form_field(%s)", [label])
        result = cursor.fetchone()[0]
        return result

def get_form_fields():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM get_form_fields()")  # SQL function returns active fields
        rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "field_label": row[0],
            "field_type": row[1],
            "required": row[2],
            "placeholder": row[3],
            "options": json.loads(row[4]) if row[4] else None,
            "order_index": row[5],
            "is_active": row[6],
        })

    return result


def activate_field_repo(label):
    with connection.cursor() as cursor:
        cursor.execute("SELECT activate_form_field(%s)", [label])
        result = cursor.fetchone()[0]
        return result



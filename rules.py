def can_approve_leave(leave_request: bool, parents_id: bool, student_name: bool) -> bool:
    return bool(leave_request and parents_id and student_name)


def leave_status(parents_arrive: bool, administration_approved: bool) -> str:
    if not parents_arrive or not administration_approved:
        return "blocked"
    return "approved"


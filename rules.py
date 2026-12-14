def can_approve_leave(leave_request, parents_id, student_name) -> bool:
    return bool(leave_request and parents_id and student_name)


def leave_status(parents_arrive, administration_approved) -> str:
    if parents_arrive and administration_approved:
        return "approved"
    return "blocked"


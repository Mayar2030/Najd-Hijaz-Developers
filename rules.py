def can_approve_leave(leave_request: bool, parents_id: bool, student_name: bool) -> bool:
    return bool(leave_request and parents_id and student_name)
        return True
    else:
        return False

def leave_status(parents_arrive , administration_approved) -> str :
    if parents_arrive == False or administration_approved == False:
        return 'blocked'
    else:
        return 'approved'


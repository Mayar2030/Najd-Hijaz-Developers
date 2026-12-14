def can_approve_leave(leave_request  , parents_id,student_name)-> bool:
    if leave_request == True and parents_id == True and student_name == True:
        return True
    else:
        return False

def leave_status(parents_arrive , administration_approved) -> str :
    if parents_arrive == False or administration_approved == False:
        return 'blocked'
    else:
        return 'approved'


def predict_resume_status(match_percentage):

    if match_percentage >= 70:
        result = "Shortlist"
    else:
        result = "Reject"

    return result
def clean_text(text):
    text = text.lower()
    text = text.strip()
    return text


def preprocess_text_data(resume_text, job_description):
    cleaned_resume = clean_text(resume_text)
    cleaned_job_description = clean_text(job_description)

    return cleaned_resume, cleaned_job_description
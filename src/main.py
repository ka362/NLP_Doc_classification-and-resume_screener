import pandas as pd

from text_preprocessing import preprocess_text_data
from resume_matcher import match_resume_with_jd
from prediction import predict_resume_status


def main():

    resumes_df = pd.read_csv(
        "data/raw/resumes.csv"
    )

    jd_df = pd.read_csv(
        "data/raw/job_descriptions.csv"
    )

    resume_text = resumes_df.iloc[0]["resume_text"]

    job_description = jd_df.iloc[0]["job_description"]

    cleaned_resume, cleaned_jd = preprocess_text_data(
        resume_text,
        job_description
    )

    match_percentage = match_resume_with_jd(
        cleaned_resume,
        cleaned_jd
    )

    result = predict_resume_status(
        match_percentage
    )

    print("\nResume Text:")
    print(resume_text)

    print("\nJob Description:")
    print(job_description)

    print("\nMatch Percentage:")
    print(match_percentage)

    print("\nResult:")
    print(result)


if __name__ == "__main__":
    main()
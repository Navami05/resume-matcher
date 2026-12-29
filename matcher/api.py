from io import BytesIO
from typing import Annotated

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from pypdf import PdfReader

from matcher.scorer import score

app = FastAPI(title="Resume Job Matcher")


@app.post("/score")
def score_resume(
    resume: Annotated[UploadFile, File()],
    job: Annotated[str, Form()],
):
    data = resume.file.read(2_000_001)
    if len(data) > 2_000_000:
        raise HTTPException(413, "File is larger than 2 MB")
    try:
        if data.startswith(b"%PDF"):
            pages = PdfReader(BytesIO(data)).pages
            text = "\n".join(page.extract_text() or "" for page in pages)
        else:
            text = data.decode("utf-8-sig")
        return score(text, job)
    except Exception as exc:
        raise HTTPException(422, "Could not read the resume or job text") from exc
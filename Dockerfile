# Python 3.9 use karein
FROM python:3.9

# Working directory set karein
WORKDIR /code

# Requirements copy aur install karein
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Baqi sara code copy karein
COPY . .

# FastAPI ko chalane ki command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]


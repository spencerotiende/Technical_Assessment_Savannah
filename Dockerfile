FROM python:3.12-slim
WORKDIR /code
ENV PYTHONUNBUFFERED=1
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir -r /code/requirements.txt
COPY ./app /code/app
RUN groupadd --system appuser && useradd --system --gid appuser --no-create-home --shell /usr/sbin/nologin appuser
USER appuser
EXPOSE 8000
CMD [ "uvicorn", "app.main:app","--port" ,"8000","--host","0.0.0.0"]
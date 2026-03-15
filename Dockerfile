FROM python:3.10
   WORKDIR /app
   COPY agent.py .
   RUN pip install flask
   CMD ["python", "agent.py"]
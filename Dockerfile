FROM python:3.12-slim

WORKDIR /app

COPY kalkulator.py test_kalkulator.py ./

CMD ["python", "kalkulator.py"]

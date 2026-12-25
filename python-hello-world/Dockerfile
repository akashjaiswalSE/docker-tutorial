FROM python:3.11-alpine3.24

WORKDIR /app

# ADD app.py .
# ADD names.txt .

ADD . .      
# COPY . . (this will also work just like ADD . .)

# CMD ["python", "/app/app.py"]

ENTRYPOINT ["python"]

CMD ["app.py"]
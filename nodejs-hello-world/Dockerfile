FROM node:22-alpine

WORKDIR /app

RUN touch names.txt

RUN echo hi

ADD . .

ENTRYPOINT ["node"]

CMD ["app.js"]
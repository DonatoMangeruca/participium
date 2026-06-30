FROM node:22

WORKDIR /usr/src/app

COPY src/frontend/package.json src/frontend/package-lock.json ./

RUN npm ci

COPY src/frontend/ .

EXPOSE 5173

CMD ["npm", "run", "dev"]

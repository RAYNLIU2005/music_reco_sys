FROM node:18-bullseye-slim AS build

WORKDIR /app

ARG NODE_HOST=http://localhost:8888
ARG NODE_ASSET_HOST=http://localhost:8888

ENV NODE_HOST=${NODE_HOST}
ENV NODE_ASSET_HOST=${NODE_ASSET_HOST}

COPY package*.json ./
RUN npm install --legacy-peer-deps

COPY . .

RUN npm run build

FROM nginx:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80

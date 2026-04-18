FROM maven:3.9.9-eclipse-temurin-8 AS build

WORKDIR /build

COPY .mvn .mvn
COPY pom.xml pom.xml

COPY src src

RUN mvn -q -DskipTests package

FROM eclipse-temurin:8-jre

WORKDIR /app

COPY --from=build /build/target/*.jar /app/app.jar

RUN mkdir -p /app/img /app/song /app/logs

EXPOSE 8888

ENTRYPOINT ["sh", "-c", "java $JAVA_OPTS -jar /app/app.jar"]

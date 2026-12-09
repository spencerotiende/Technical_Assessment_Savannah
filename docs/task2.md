Created a docker file with python:3.12-slim as the base image
installed dependencies before copying app code
changed user from root user to a non privilleged user
wrote a .dockerignore file to keep secrets from being committed
wrote a docker compose service for the app next to the db srvice
mapped the app port 8001 to 8000 

challenges
port clash ; port 8000 was already taken by another app so i switched to 8001

AI 
docker compose boiler plate
dockerfile reviews

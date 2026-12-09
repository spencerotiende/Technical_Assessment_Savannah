Tool of choice was github actions
set up the pipeline to run automated tests using pytest
dockerizeed the task-api and exported it as a .tar
Connected github with Ms Azure using openID connect authentication
Uploaded the docker image to azure blob storage
Configured teh azure vm managed identity to download the deployment artifact(the .tar that i initially exported from docker)
Used Azure VM Run Command to execute the deployment process remotely
deployed the application and PostgreSQL database using Docker Compose

Challenges
Configuring secure authentication between GitHub Actions and Azure using OIDC was an entirely new concept
setting up the appropriate Azure permissions for artifact access and remote VM deployment
configuring managed identity permissions to allow the VM to retrieve deployment artifacts from Blob Storage

AI usage
how to configure the auth between actions and azure using oidc
writing the tests
help me navigating the app registration sector in azure in order to set up the iodc

Time
3hrs 3min 

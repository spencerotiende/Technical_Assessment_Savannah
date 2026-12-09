Deployed Prometheus on the Azure vm using docker
Set up prometheus to to monitor the sample task api
integrated prometheus-fast-api-instrumentator into the app to expose metrics through /metrics
set up prmetheus to scrape at an interval of 15 sec
Created an alert called SampleTaskApiDown alert that fires when prometheus cannot scrape the api for atleast one minute
Drafted an incident response procedure covering detection investigation,recovery and verification
Metrics monitored were:
- HTTP request count: Number of requests received.
- Request duration: How long the API takes to process requests.
- HTTP request size: Size of incoming requests.
- HTTP response size: Size of outgoing responses.
- Requests by status code: Distribution of responses eg 2**s,5**s

Testing and results
Verified that bot prometheus and the api were reporting up
Simulated an application outage by stopping the API container
Confirmed that prometheus detected it and alert satus changed to firing
Prometheus cleared the alert after recovery

Challenges
Was able to deploy grafana with docker but accessing it in localhost:3000 did not work even though the container was up and running
Tried trouble shooting by checking logs and even created a new data volum but was still unsuccessful

AI
Used it for grafana troubleshooting
Used it to write prometheus.yml and alerts.yml

Time
1245-~1450hrs
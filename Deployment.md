# Docker & Kubernetes Deployment  

Aurora CloudBank Symbolic can be deployed in containerized environments using Docker and orchestrated across clusters with Kubernetes.  

## Docker Deployment  

You can build and run the API server in a single container using the provided Dockerfile:  

```bash
# Build the image
docker build -t aurora-cloudbank-symbolic .

# Run the container exposing port 8000
docker run -p 8000:8000 --env-file .env aurora-cloudbank-symbolic
```  

Ensure that your `.env` file contains the necessary configuration values for memory, quantum providers, telemetry services, and API keys.  

## Docker Compose  

For multi-service setups (e.g., API + databases + external services), use a `docker-compose.yml` file. A sample compose file might define services for the API, a PostgreSQL database, and a Redis cache. Run:  

```bash
docker compose up --build
```  

## Kubernetes Deployment  

For production scale, deploy CloudBank Symbolic on a Kubernetes cluster. Create a `Deployment` resource for the API and define `Service` objects to expose it. Configure secrets and ConfigMaps for environment variables. Example steps:  

1. Build and push a container image to your registry.  
2. Create Kubernetes manifests (`deployment.yaml`, `service.yaml`, `configmap.yaml`, `secret.yaml`).  
3. Apply the manifests with `kubectl apply -f k8s/`.  
4. Use ingress or service mesh to route external traffic.  

You can use Helm charts to manage configuration values and simplify updates.  

## Next Steps  

Refer to your infrastructure team's guidelines for customizing the deployment to your environment. For local development, the Quick Start and Installation pages may suffice. For scalable deployment, integrate monitoring and autoscaling using the R-2 Telemetry system and Kubernetes Horizontal Pod Autoscaler.

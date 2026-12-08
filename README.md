# BuildPiper Microservices Dummy

A lightweight replacement for the original Hipster Shop application, intended for controlled BuildPiper QA testing.

## What it contains

- 11 independently buildable services (including the load-generator slot), each serving a simple HTML page with its own heading.
- Each service has its own Dockerfile and Kubernetes Deployment + ClusterIP Service.
- `/healthz` and `/readyz` endpoints for liveness/readiness probes.
- Runtime environment variables, optional ConfigMap and optional Secret integration.
- Kubernetes labels, annotations, resource requests/limits, and restrictive non-root container security settings.
- No application dependency downloads, package-manager installs, `curl`, `wget`, shell scripts, or external executable downloads during image build.

## Services

`adservice`, `cartservice`, `checkoutservice`, `currencyservice`, `emailservice`, `frontend`, `loadgenerator`, `paymentservice`, `productcatalogservice`, `recommendationservice`, `shippingservice`.

## Build one service

From the repository root:

```bash
docker build -t productcatalogservice:latest ./src/productcatalogservice
```

Repeat with another service directory. In BuildPiper, set the corresponding Docker build context to `src/<service-name>` and use that directory's Dockerfile.

## Deploy

Apply the shared ConfigMap and only the service manifests you need in your approved QA namespace:

```bash
kubectl apply -f kubernetes-manifests/00-demo-config.yaml
kubectl apply -f kubernetes-manifests/productcatalogservice.yaml
```

The manifests use ClusterIP only; they do not create public LoadBalancer services or Ingress resources. To view a page from an environment where kubectl access is permitted:

```bash
kubectl port-forward svc/productcatalogservice 8080:80
```

Then open `http://localhost:8080`.

## Optional Secret test

The manifests reference `buildpiper-demo-secret` optionally. Create it through your approved secret-management workflow or, for a disposable local test only:

```bash
kubectl create secret generic buildpiper-demo-secret --from-literal=demo-token='test-only-value'
```

The page only displays whether the secret is configured; it never displays the secret value. Do not put real company credentials in this demo.

## BuildPiper QA coverage

- Build hooks: use harmless `echo`, `pwd`, `date`, and `ls` commands.
- Docker build arguments: each Dockerfile accepts `SERVICE_NAME` as an ARG.
- Image labels: inspect the OCI title/description labels.
- Runtime variables: `APP_ENV`, `DEMO_MESSAGE`, `PORT`.
- ConfigMap: `DEMO_CONFIG`.
- Secret: `DEMO_TOKEN` (presence only is shown).
- Deploy hooks: test before/after deployment with marker commands.
- Probes: `/healthz` and `/readyz`.
- Kubernetes labels/annotations, resource requests/limits, and security context are included.

## Important limitations

This is deliberately a collection of independent page services, not a functional e-commerce application. The services do not call each other and there is no database, Redis, checkout flow, or real load generation. The `loadgenerator` entry is also a simple page service, not a traffic generator. The goal is BuildPiper build/deploy configuration testing.

The Dockerfiles use the `python:3.12-slim` tag. For company-cluster use, have DevOps approve the base image and preferably pin it to an approved immutable digest. Scan the built images before deployment. These files are a minimal QA starting point, not a security certification.

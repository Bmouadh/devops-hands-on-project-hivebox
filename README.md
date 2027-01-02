[![Dynamic DevOps Roadmap](https://img.shields.io/badge/Dynamic_DevOps_Roadmap-559e11?style=for-the-badge&logo=Vercel&logoColor=white)](https://devopsroadmap.io/getting-started/)
[![Community](https://img.shields.io/badge/Join_Community-%23FF6719?style=for-the-badge&logo=substack&logoColor=white)](https://newsletter.devopsroadmap.io/subscribe)
[![Telegram Group](https://img.shields.io/badge/Telegram_Group-%232ca5e0?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/DevOpsHive/985)
[![Fork on GitHub](https://img.shields.io/badge/Fork_On_GitHub-%2336465D?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork)

# HiveBox - DevOps End-to-End Hands-On Project

<p align="center">
  <a href="https://devopsroadmap.io/projects/hivebox" style="display: block; padding: .5em 0; text-align: center;">
    <img alt="HiveBox - DevOps End-to-End Hands-On Project" border="0" width="90%" src="https://devopsroadmap.io/img/projects/hivebox-devops-end-to-end-project.png" />
  </a>
</p>

> [!CAUTION]
> **[Fork](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork)** this repo, and create PRs in your fork, **NOT** in this repo!

> [!TIP]
> If you are looking for the full roadmap, including this project, go back to the [getting started](https://devopsroadmap.io/getting-started) page.

This repository is the starting point for [HiveBox](https://devopsroadmap.io/projects/hivebox/), the end-to-end hands-on project.

You can fork this repository and start implementing the [HiveBox](https://devopsroadmap.io/projects/hivebox/) project. HiveBox project follows the same Dynamic MVP-style mindset used in the [roadmap](https://devopsroadmap.io/).

The project aims to cover the whole Software Development Life Cycle (SDLC). That means each phase will cover all aspects of DevOps, such as planning, coding, containers, testing, continuous integration, continuous delivery, infrastructure, etc.

Happy DevOpsing ♾️

## Before you start

Here is a pre-start checklist:

- ⭐ <a target="_blank" href="https://github.com/DevOpsHiveHQ/dynamic-devops-roadmap">Star the **roadmap** repo</a> on GitHub for better visibility.
- ✉️ <a target="_blank" href="https://newsletter.devopsroadmap.io/subscribe">Join the community</a> for the project community activities, which include mentorship, job posting, online meetings, workshops, career tips and tricks, and more.
- 🌐 <a target="_blank" href="https://t.me/DevOpsHive/985">Join the Telegram group</a> for interactive communication.

## Preparation

- [Create GitHub account](https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github) (if you don't have one), then [fork this repository](https://github.com/DevOpsHiveHQ/devops-hands-on-project-hivebox/fork) and start from there.
- [Create GitHub project board](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project) for this repository (use `Kanban` template).
- Each phase should be presented as a pull request against the `main` branch. Don’t push directly to the main branch!
- Document as you go. Always assume that someone else will read your project at any phase.
- You can get senseBox IDs by checking the [openSenseMap](https://opensensemap.org/) website. Use 3 senseBox IDs close to each other (you can use the following [5eba5fbad46fb8001b799786](https://opensensemap.org/explore/5eba5fbad46fb8001b799786), [5c21ff8f919bf8001adf2488](https://opensensemap.org/explore/5c21ff8f919bf8001adf2488), and [5ade1acf223bd80019a1011c](https://opensensemap.org/explore/5ade1acf223bd80019a1011c)). Just copy the IDs, you will need them in the next steps.

<br/>
<p align="center">
  <a href="https://devopsroadmap.io/projects/hivebox/" imageanchor="1">
    <img src="https://img.shields.io/badge/Get_Started_Now-559e11?style=for-the-badge&logo=Vercel&logoColor=white" />
  </a><br/>
</p>

---

## Prerequisits

- [UV](https://docs.astral.sh/uv/)

## Implementation

### Build the container

```bash
docker buildx build -t hivebox:latest -n hivebox  .
```

### Start the container

```bash
docker run -d --name hivebox hivebox:latest
```

> Or just run ```docker compose up --build```

### For API documentation

Open the browser on the localhost port 8000 ```http://localhost:8000/docs```

### Check the log of the container

```bash
docker logs -f hivebox
```

### Run on KIND with Gateway API

Requires Docker, KIND, kubectl, and Helm 3.

Create a KIND cluster with host ports 80 and 443 mapped to the NodePorts used
by the NGINX Gateway Fabric data plane:

```bash
kind create cluster --name hivebox --config kind-config.yaml
```

Install the Gateway API standard CRDs and NGINX Gateway Fabric:

```bash
kubectl kustomize "https://github.com/nginx/nginx-gateway-fabric/config/crd/gateway-api/standard?ref=v2.9.2" | kubectl apply -f -
helm install ngf oci://ghcr.io/nginx/charts/nginx-gateway-fabric --version 2.9.2 --create-namespace --namespace nginx-gateway --set nginx.service.type=NodePort --set-json 'nginx.service.nodePorts=[{"port":30080,"listenerPort":80},{"port":30443,"listenerPort":443}]' --wait --timeout 5m
```

Build the application image, load it into the cluster, and apply the manifests:

```bash
docker build -t hivebox:latest .
kind load docker-image hivebox:latest --name hivebox
kubectl apply -f k8s/hivebox.yaml
```

The `Gateway` and `HTTPRoute` expose the app at `hivebox.local`. Add
`127.0.0.1 hivebox.local` to your hosts file
(`C:\Windows\System32\drivers\etc\hosts` on Windows), then open
`http://hivebox.local/` or `http://hivebox.local/version`. This example
configures HTTP only; HTTPS needs a TLS listener and certificate.

## Testing

```bash
uv run -m unittest discover -s tests -v
```

## Continuous integration

The GitHub Actions workflow runs Dockerfile and Python linting, integration
tests, a Docker image build, and a Terrascan scan of the Kubernetes manifests
and a Semgrep scan of the code for pushes and pull requests targeting `main`.
The Semgrep scan checks the Python application and tests with the `p/python`
ruleset and requires no account or token. A failed Semgrep or Terrascan scan
fails the workflow.

## Continuous delivery

Push a semantic version tag to build and publish the Docker image to GitHub
Container Registry (GHCR):

```bash
git tag v1.2.3
git push origin v1.2.3
```

The release workflow publishes
`ghcr.io/bmouadh/devops-hands-on-project-hivebox` with `1.2.3`, `1.2`, `1`,
and `latest` tags. It uses the repository's `GITHUB_TOKEN`; no separate
registry credentials are required. The repository must allow GitHub Actions
to write packages.

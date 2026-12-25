# Hi, I'm Brayan

**Platform and Cloud Engineer. I run Kubernetes platforms by day and build open-source tools for them in Rust.**

- **Now:** Platform Infrastructure Engineer at **Roche**, working on Kubernetes, GPU inference and cloud infrastructure
- **Before:** Cloud Infrastructure Architect at **Amazon Web Services**, leading enterprise cloud migrations for banks and energy companies
- **Certified:** Kubestronaut, AWS DevOps Engineer Professional, Azure Solutions Architect Expert, and NVIDIA AI Infrastructure and Operations

Based in Madrid, Spain.

[Website](https://brayanto.dev) · [Blog](https://brayanto.dev/blog) · [LinkedIn](https://www.linkedin.com/in/brayan-torres-re7a9839137/) · [Credly](https://www.credly.com/users/brayan-andres-torres-contreras) · [Email](mailto:brayantcwork@gmail.com)

<p align="center">
  <a href="https://github.com/Brayantcw?tab=overview">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Brayantcw/brayantcw/output/contributions-dark.svg"/>
      <img src="https://raw.githubusercontent.com/Brayantcw/brayantcw/output/contributions-light.svg" alt="My GitHub contributions over the last year" width="100%"/>
    </picture>
  </a>
</p>

## Latest project: [kroak](https://github.com/Brayantcw/kroak)

**A fast terminal UI for Kubernetes and an alternative to k9s, written in Rust for big clusters.**

<p align="center">
  <a href="https://github.com/Brayantcw/kroak"><img src="https://raw.githubusercontent.com/Brayantcw/kroak/main/assets/demo.gif" alt="kroak filtering pods, following merged logs and showing the service map" width="850"/></a>
</p>

- **Light on big clusters:** under 40 MB of memory with 10,000 simulated pods on a local cluster ([how it was measured](https://github.com/Brayantcw/kroak#quick-on-big-clusters))
- **See the whole cluster:** a map of every node, and a map of traffic from ingress to pods that shows what is broken
- **Work without leaving it:** merged logs, shells, port-forwards, and a diff before any edit is saved

```sh
brew install brayantcw/tap/kroak
kroak --read-only
```

## Projects

**Tools**

* [kroak](https://github.com/Brayantcw/kroak) - fast Kubernetes terminal UI in Rust, with live resources, merged logs, shells and service maps
* [RustyDraw](https://github.com/Brayantcw/RustyDraw) - native macOS app and Rust CLI for architecture diagrams you can draw, generate from code, or edit with AI agents over MCP
* [simple-mac-claude-usage](https://github.com/Brayantcw/simple-mac-claude-usage) - tiny macOS menu bar app in Swift that shows Claude plan limits and Claude Code token use

**AI infrastructure on Kubernetes**

* [local-k8s-ai-environment](https://github.com/Brayantcw/local-k8s-ai-environment) - NVIDIA GPU passthrough into pods on a local kind cluster, checked with a CUDA smoke test
* [gke-kubeflow-deployment](https://github.com/Brayantcw/gke-kubeflow-deployment) - Kubeflow on a private GKE cluster, with Terraform for the cloud and ArgoCD for everything inside
* [kserve_k8s_setup](https://github.com/Brayantcw/kserve_k8s_setup) - model inference on EKS with KServe, Karpenter, load tests and autoscaling on custom metrics
* [local-ai-agent](https://github.com/Brayantcw/local-ai-agent) - AI agent on a local cluster with Ollama, FastAPI, Grafana dashboards and Kyverno policies
* [Model-testing](https://github.com/Brayantcw/Model-testing) - A/B testing for ML models with KServe canary traffic and Kubeflow Pipelines
* [local_mlops](https://github.com/Brayantcw/local_mlops) - Kubeflow Pipelines, MLflow and MinIO on your laptop with one `make up`
* [Medical RAG pipeline](https://github.com/Brayantcw/TFM-MDE-BRAYAN-TORRES) - award-winning master's thesis: search and question answering over medical research with Airflow and Weaviate

## Writing

* [Does telling a skin-cancer model where to look actually help?](https://brayanto.dev/blog/mask-guided-skin-lesion-classification) - a walkthrough of my CSML 2026 paper
* [Building a solid EKS Terraform module: from networking to zero-downtime upgrades](https://brayanto.dev/blog/building-solid-eks-terraform-module)
* [Building an end-to-end AI agent on Kubernetes](https://brayanto.dev/blog/local-ai-agent-kubernetes)
* [ML inference on EKS with KServe: autoscaling, monitoring and tradeoffs](https://brayanto.dev/blog/kserve-eks-ml-inference)
* [Production-ready Kubeflow on GKE with Terraform and ArgoCD](https://brayanto.dev/blog/gke-kubeflow-gitops)

[All posts](https://brayanto.dev/blog)

## Day job highlights

- Migrated **~30 production clusters** from RKE1 to RKE2 and cloud in **~60% of the estimated time**.
- Scaled Amazon EKS from MVP to a **large fleet of multi-region production clusters**; moved internal customers on-prem → EKS in 3 months with cutovers in seconds.
- Zero-downtime cluster upgrades via CI/CD and GitOps: **hours → minutes**.
- Automated observability with 100% infra coverage: **incident resolution time −60%**.
- AWS: led migration teams of **up to 12 engineers**; moved a bank's web platform from IBM to EKS microservices (**release time −60%**); cut a customer's AWS TCO by **~40%**.

## Stack

**Platform & compute**

<p>
  <img src="https://skillicons.dev/icons?i=kubernetes,aws,azure,gcp,docker,linux" alt="Kubernetes, AWS, Azure, GCP, Docker, Linux" height="42"/>
</p>
<p>
  <img src="https://img.shields.io/badge/RKE2-0075A8?style=flat-square" alt="RKE2"/>
  <img src="https://img.shields.io/badge/Karpenter-232F3E?style=flat-square" alt="Karpenter"/>
  <img src="https://img.shields.io/badge/Cilium-F8C517?style=flat-square" alt="Cilium"/>
  <img src="https://img.shields.io/badge/Portworx-1E7FC4?style=flat-square" alt="Portworx"/>
</p>

**GPU & inference**

<p>
  <img src="https://img.shields.io/badge/NVIDIA%20GPU%20Operator-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA GPU Operator"/>
  <img src="https://img.shields.io/badge/Triton%20Inference%20Server-76B900?style=flat-square" alt="Triton Inference Server"/>
  <img src="https://img.shields.io/badge/Ray%20Serve-028CF0?style=flat-square" alt="Ray Serve"/>
</p>

**Delivery & observability**

<p>
  <img src="https://skillicons.dev/icons?i=terraform,githubactions,prometheus,grafana" alt="Terraform, GitHub Actions, Prometheus, Grafana" height="42"/>
</p>
<p>
  <img src="https://img.shields.io/badge/ArgoCD-EF7B4D?style=flat-square&logo=argo&logoColor=white" alt="ArgoCD"/>
  <img src="https://img.shields.io/badge/Vault-FFEC6E?style=flat-square&logo=vault&logoColor=black" alt="Vault"/>
  <img src="https://img.shields.io/badge/Sysdig-00AEC7?style=flat-square" alt="Sysdig"/>
  <img src="https://img.shields.io/badge/Kubewarden-0F3A5F?style=flat-square" alt="Kubewarden"/>
</p>

**Data & languages**

<p>
  <img src="https://skillicons.dev/icons?i=rust,python,go,bash,postgres,redis" alt="Rust, Python, Go, Bash, PostgreSQL, Redis" height="42"/>
</p>
<p>
  <img src="https://img.shields.io/badge/Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white" alt="Apache Airflow"/>
</p>

## Background

<details>
<summary><b>What I work on</b></summary>

**GPU-accelerated Kubernetes** — NVIDIA GPU Operator on GPU node pools; Triton Inference Server and Ray Serve for production inference, plus ML training workloads.

**Capacity and cost** — Karpenter tuning across GPU-backed NodePools: consolidation, disruption budgets, workload density. Throughput for high-compute ML jobs against reliability and GPU spend.

**Platform delivery** — Terraform modules for EKS adopted organization-wide, GitOps with ArgoCD, and CI/CD that owns the cloud cluster fleet lifecycle.

**Security under GxP** — Kubewarden admission and mutation policies (no root, no privilege escalation), vulnerability scanning reported to app owners, automated quarantine of critical CVEs, Vault for secrets.

**Observability** — Prometheus, Grafana and Sysdig with SLO dashboards and automated alerting.

**The unglamorous half** — ingress and DNS, node lifecycle, image distribution, control-plane failures, and GPU driver/runtime mismatches.

</details>

<details>
<summary><b>Experience</b>: Roche, AWS, TD Synnex</summary>

### Platform Infrastructure Engineer (L6) @ Roche · Madrid · Aug 2024 – Present

- Run a worldwide multi-tenant Kubernetes platform — on-prem RKE2 (bare metal and virtualized), Amazon EKS and Azure — serving **hundreds of enterprise apps** at **99.9% uptime**; on-call in a multinational team.
- Migrated **~30 production clusters** from RKE1 to RKE2 and cloud in **~60% of the estimated time**, using a Python portfolio-assessment tool built on Rancher data; scaled EKS from MVP to a large multi-region fleet and moved internal customers on-prem → EKS in 3 months.
- Own CI/CD and GitOps (ArgoCD) for the cloud cluster fleet: zero-downtime upgrades cut from **hours to minutes**; Terraform modules for EKS adopted organization-wide.
- Operate GPU node pools with the NVIDIA GPU Operator for production inference (Triton, Ray Serve) and ML training; tune Karpenter for consolidation, disruption budgets and workload density.
- Replaced manual alerts and dashboards with automated Prometheus, Grafana and Sysdig (100% infra coverage), cutting **incident resolution time 60%**; enforce Kubewarden policies, CVE quarantine and Vault under GxP.

### Cloud Infrastructure Architect, Professional Services @ Amazon Web Services · Bogotá · Nov 2021 – Jul 2024

- Led customer-side migration units of **up to 12 engineers** on all-in migrations for financial services and energy customers, including Fortune 500 companies.
- Migrated 4 core apps for a major Colombian bank; moved a bank's entire web portal platform (thousands of pages) from IBM to microservices on EKS, cutting **production release time 60%**.
- Reduced a customer's AWS TCO by **~40%**; delivered data lakes, microservice architectures and event-driven solutions.
- Led incident response and root cause analysis; coached engineers, ran technical interviews and mentored in the AWS Tech U program.

### Business Manager, Cloud @ TD Synnex · Feb 2021 – Nov 2021

- Designed architectures and ran pre-sales for **100+ organizations**, growing pipeline by **$1M+ USD**.
- Built a partner program that certified **30+ partners**.
- Previously Presales Trainee, Cloud (Mar 2020 – Feb 2021).

</details>

<details>
<summary><b>Education</b>: MSc Artificial Intelligence at UT Austin (in progress)</summary>

**MSc Artificial Intelligence** — The University of Texas at Austin · Jun 2026 – Present
Coursework: Deep Learning, Machine Learning, NLP, Reinforcement Learning, agentic systems.

**Master in Big Data & Data Engineering** — Universidad Complutense de Madrid · Aug 2024 – Aug 2025 · GPA 9.3/10
Award-winning thesis: production RAG pipeline for pharmaceutical/medical research on GCP — Airflow, Weaviate, PostgreSQL, Kubernetes.

**BSc Electronic Engineering** — Universidad de los Andes, Colombia · Jan 2016 – Mar 2020

</details>

### Certifications

<details>
<summary><b>NVIDIA</b> (1)</summary>

| Certification | Badge | Year |
|--------------|-------|------|
| **NVIDIA-Certified Associate: AI Infrastructure and Operations** | <img src="https://images.credly.com/images/3d924691-436a-4fb6-b19b-1005ccbb6135/blob" width="60"/> | 2026 |

</details>

<details>
<summary><b>AWS</b> (9)</summary>

| Certification | Badge | Year |
|--------------|-------|------|
| **AWS Certified Machine Learning Engineer – Associate** | <img src="https://images.credly.com/images/1a634b4e-3d6b-4a74-b118-c0dcb429e8d2/image.png" width="60"/> | 2025 |
| **AWS Certified AI Practitioner** | <img src="https://images.credly.com/images/4d4693bb-530e-4bca-9327-de07f3aa2348/image.png" width="60"/> | 2025 |
| **AWS Certified Data Engineer – Associate** | <img src="https://images.credly.com/images/e5c85d7f-4e50-431e-b5af-fa9d9b0596e7/image.png" width="60"/> | 2024 |
| **AWS Certified DevOps Engineer – Professional** | <img src="https://images.credly.com/images/bd31ef42-d460-493e-8503-39592aaf0458/image.png" width="60"/> | 2022 |
| **AWS Certified SysOps Administrator – Associate** | <img src="https://images.credly.com/images/f0d3fbb9-bfa7-4017-9989-7bde8eaf42b1/image.png" width="60"/> | 2022 |
| **AWS Certified Developer – Associate** | <img src="https://images.credly.com/images/b9feab85-1a43-4f6c-99a5-631b88d5461b/image.png" width="60"/> | 2021 |
| **AWS Certified Solutions Architect – Associate** | <img src="https://images.credly.com/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png" width="60"/> | 2021 |
| **AWS Certified Cloud Practitioner** | <img src="https://images.credly.com/images/00634f82-b07f-4bbd-a6bb-53de397fc3a6/image.png" width="60"/> | 2021 |
| **Well-Architected Proficient** | <img src="https://images.credly.com/images/b870667f-00a3-48d7-b988-9c02b441b883/image.png" width="60"/> | 2022 |

</details>

<details>
<summary><b>Kubernetes / CNCF</b> (6)</summary>

| Certification | Badge | Year |
|--------------|-------|------|
| **Kubestronaut** (all 5 CNCF Kubernetes certifications) | <img src="https://images.credly.com/images/cd6c6449-6814-4613-a2d3-13cf4ac5be4f/image.png" width="60"/> | 2024 |
| **CKS: Certified Kubernetes Security Specialist** | <img src="https://images.credly.com/images/9945dfcb-1cca-4529-85e6-db1be3782210/kubernetes-security-specialist-logo2.png" width="60"/> | 2024 |
| **CKA: Certified Kubernetes Administrator** | <img src="https://images.credly.com/images/8b8ed108-e77d-4396-ac59-2504583b9d54/cka_from_cncfsite__281_29.png" width="60"/> | 2023 |
| **CKAD: Certified Kubernetes Application Developer** | <img src="https://images.credly.com/images/cc8adc83-1dc6-4d57-8e20-22171247e052/blob" width="60"/> | 2023 |
| **KCSA: Kubernetes and Cloud Native Security Associate** | <img src="https://images.credly.com/images/67dd8a95-8876-4051-9cb9-3d97c204f85a/image.png" width="60"/> | 2024 |
| **KCNA: Kubernetes and Cloud Native Associate** | <img src="https://images.credly.com/images/f28f1d88-428a-47f6-95b5-7da1dd6c1000/KCNA_badge.png" width="60"/> | 2024 |

</details>

<details>
<summary><b>Microsoft Azure</b> (9)</summary>

| Certification | Badge | Year |
|--------------|-------|------|
| **Azure Solutions Architect Expert** | <img src="https://images.credly.com/images/987adb7e-49be-4e24-b67e-55986bd3fe66/azure-solutions-architect-expert-600x600.png" width="60"/> | 2020 |
| **Azure AI Engineer Associate** | <img src="https://images.credly.com/images/61f56aa4-16fd-403c-90bc-1d90dba1fa99/image.png" width="60"/> | 2021 |
| **Azure Data Scientist Associate** | <img src="https://images.credly.com/images/5c8fca38-b0d2-49e5-9ad2-f3f8e79b327f/azure-data-scientist-associate-600x600.png" width="60"/> | 2021 |
| **Azure Security Engineer Associate** | <img src="https://images.credly.com/images/1ad16b6f-2c71-4a2e-ae74-ec69c4766039/azure-security-engineer-associate600x600.png" width="60"/> | 2020 |
| **Azure Data Fundamentals** | <img src="https://images.credly.com/images/70eb1e3f-d4de-4377-a062-b20fb29594ea/azure-data-fundamentals-600x600.png" width="60"/> | 2020 |
| **Azure AI Fundamentals** | <img src="https://images.credly.com/images/4136ced8-75d5-4afb-8677-40b6236e2672/azure-ai-fundamentals-600x600.png" width="60"/> | 2020 |
| **Azure Fundamentals** | <img src="https://images.credly.com/images/be8fcaeb-c769-4858-b567-ffaaa73ce8cf/image.png" width="60"/> | 2020 |
| **Power Platform App Maker Associate** | <img src="https://images.credly.com/images/60030167-ab95-46aa-8391-c069102e5602/power-platform-app-maker-600x600.png" width="60"/> | 2021 |
| **Power Platform Fundamentals** | <img src="https://images.credly.com/images/2a6251f2-737b-4bf6-9190-d77570cc76fc/CERT-Fundamentals-Power-Platform.png" width="60"/> | 2020 |

</details>

<details>
<summary><b>HashiCorp</b> (1)</summary>

| Certification | Badge | Year |
|--------------|-------|------|
| **HashiCorp Certified: Terraform Associate (003)** | <img src="https://images.credly.com/images/6727cc49-654e-4d0d-8f17-0baa5e1be7f1/blob" width="60"/> | 2024 |

</details>

<p align="center">
  <a href="https://www.credly.com/users/brayan-andres-torres-contreras">
    <img src="https://img.shields.io/badge/View_All_Certifications-FF6B00?style=for-the-badge&logo=credly&logoColor=white" alt="View All on Credly"/>
  </a>
</p>

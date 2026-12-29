---
title: "About Me"
date: 2025-07-26T12:00:00-00:00
draft: false
author: "Brayan Torres"
description: "Brayan Torres | Platform Engineer — Kubernetes & AI Infrastructure"
hidemeta: false
comments: false
disableHLJS: false
disableShare: false
hideSummary: false
searchHidden: false
ShowReadingTime: true
ShowBreadCrumbs: true
ShowPostNavLinks: true
ShowWordCount: true
---

# About Brayan Torres

## Platform Engineer — Kubernetes & AI Infrastructure

I'm Brayan, a platform engineer based in Madrid. At Roche, I work on Kubernetes and GPU infrastructure for training and inference. Before that, I helped banks and energy companies move applications to AWS.

I build open-source tools to make my work easier. I’m also studying artificial intelligence at The University of Texas at Austin.

## Experience

### Platform Infrastructure Engineer (L6) — Roche *(Aug 2024 – Present)*

My team runs a shared Kubernetes platform across our data centers, AWS and Azure. Hundreds of applications run on it. I configured NVIDIA GPU Operator and support training and inference workloads on EKS with NVIDIA Triton and Ray.

I led the migration of about 30 production clusters from RKE1 to RKE2 and cloud environments. I also automated upgrades with Terraform and Argo CD, cutting the time from hours to minutes without taking applications offline.

**Key technologies:** Cloud Architecture, Enterprise Architecture, Kubernetes, GPU Infrastructure, CI/CD, Site Reliability, Infrastructure as Code, GitOps

### Cloud Infrastructure Architect, Professional Services — Amazon Web Services *(Nov 2021 – Jul 2024)*

Led customer-side migration units of up to 12 engineers on all-in cloud migrations for financial services and energy customers, including Fortune 500 companies. Moved a bank's entire web portal platform from IBM to microservices on Amazon EKS, cutting production release time by 60%, and reduced a customer's AWS TCO by ~40%. Delivered data lakes, microservice architectures and event-driven solutions. Mentored new hires through the Tech U program.

**Key technologies:** AWS Cloud, Cloud Migrations, Cloud Refactoring, Site Reliability, Operations, Enterprise Architecture, Kubernetes, Serverless

### Business Manager, Cloud — TD Synnex *(Feb 2021 – Nov 2021)*

Led cloud solution architecture and business development for over 100 organizations, designing tailored Azure and AWS infrastructure solutions during the presales process. Developed and executed cloud adoption strategies that expanded the sales pipeline by over $1 million USD. Created technical demonstrations for new cloud products and established a partner enablement program that certified over 30 partners in Azure and AWS technologies.

**Key technologies:** Sales, Technical Demos, Cloud Architecture, Startup Development, AWS, Azure, Business Development

## Technologies

**Cloud Platforms:**
- Amazon Web Services (AWS)
- Microsoft Azure
- Google Cloud Platform (GCP)

**Container & Orchestration:**
- Kubernetes, Docker, Helm, Rancher, Karpenter, Portworx
- Terraform, CloudFormation, Argo CD

**Big Data & ML Infrastructure:**
- Apache Airflow, Databricks
- Kubeflow, NVIDIA GPU Operator, Triton Inference Server, Ray, Python

**Databases:**
- PostgreSQL, MongoDB, Redis
- Weaviate, Elasticsearch

**Monitoring & CI/CD:**
- Prometheus, Grafana, Sysdig
- GitHub Actions, GitLab CI

**Tools & OS:**
- Linux, Red Hat, Git

## Education

- **Master of Artificial Intelligence** — The University of Texas at Austin *(Jun 2026 – Present)*
  - Coursework: Deep Learning, Machine Learning, NLP, Reinforcement Learning, agentic systems
- **Master in Big Data & Data Engineering** — Universidad Complutense Madrid *(Aug 2024 – Aug 2025)*
  - GPA 9.3/10
  - Specialized in ML Infrastructure and Big Data processing
  - Award-winning thesis on searching PubMed papers and synthetic patient records
- **Bachelor of Electronic Engineering** — Universidad de los Andes *(Jan 2016 – Mar 2020)*
  - Major in Electronic and Computer Engineering with focus on software systems and infrastructure

## Selected work

- **[kroak](https://github.com/Brayantcw/kroak)**: A terminal UI for checking resource use and reading pod logs on shared Kubernetes clusters.
- **[Model serving on EKS](https://github.com/Brayantcw/kserve_k8s_setup)**: I measured how quickly KServe and Karpenter responded to spikes in inference traffic.
- **[Medical literature retrieval](https://github.com/Brayantcw/TFM-MDE-BRAYAN-TORRES)**: For my thesis, I used Airflow and Weaviate to search PubMed papers and synthetic patient records.
- **[Kubernetes support agent](https://github.com/Brayantcw/Kubernetes_ai_agent)**: I connected Google ADK to a Kubernetes cluster through MCP to see how an agent would investigate a failing application.
- **[Kubeflow on GKE](https://github.com/Brayantcw/gke-kubeflow-deployment)**: Terraform creates the cluster and Argo CD installs Kubeflow in dependency order.

## Certifications

### NVIDIA
- **NVIDIA-Certified Associate: AI Infrastructure and Operations** (2026)

### Kubernetes & Cloud Native (CNCF)
- **Kubestronaut** (2024) — All 5 CNCF Kubernetes certifications
- **CKS: Certified Kubernetes Security Specialist** (2024)
- **CKA: Certified Kubernetes Administrator** (2023)
- **CKAD: Certified Kubernetes Application Developer** (2023)
- **KCSA: Kubernetes and Cloud Native Security Associate** (2024)
- **KCNA: Kubernetes and Cloud Native Associate** (2024)

### AWS Certifications
- **AWS Certified Machine Learning Engineer – Associate** (2025)
- **AWS Certified AI Practitioner** (2025)
- **AWS Certified Data Engineer – Associate** (2024)
- **AWS Certified DevOps Engineer – Professional** (2022)
- **AWS Certified SysOps Administrator – Associate** (2022)
- **AWS Certified Developer – Associate** (2021)
- **AWS Certified Solutions Architect – Associate** (2021)
- **AWS Certified Cloud Practitioner** (2021)
- **Well-Architected Proficient** (2022)
- **AWS Knowledge: Serverless** (2023)

### Microsoft Azure Certifications
- **Azure Solutions Architect Expert** (2020)
- **Azure AI Engineer Associate** (2021)
- **Azure Data Scientist Associate** (2021)
- **Azure Security Engineer Associate** (2020)
- **Azure Data Fundamentals** (2020)
- **Azure AI Fundamentals** (2020)
- **Azure Fundamentals** (2020)
- **Power Platform App Maker Associate** (2021)
- **Power Platform Fundamentals** (2020)

### Infrastructure as Code
- **HashiCorp Certified: Terraform Associate (003)** (2024)

[View all my certifications on Credly →](https://www.credly.com/users/brayan-andres-torres-contreras)

## Contact

- 🌐 **Website**: [brayanto.dev](https://brayanto.dev/)
- 🐙 **GitHub**: [@Brayantcw](https://github.com/Brayantcw)
- 💼 **LinkedIn**: [Brayan Torres](https://www.linkedin.com/in/brayan-torres-re7a9839137/)
- 📧 **Email**: [brayantcwork@gmail.com](mailto:brayantcwork@gmail.com)
- 📍 **Location**: Madrid, Spain

## Engineering notes

I write about [the tools I build and the problems I run into](https://brayanto.dev/blog), from comparing CPU requests with actual usage to testing how quickly a model can serve its first prediction.
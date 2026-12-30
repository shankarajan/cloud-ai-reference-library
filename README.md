# cloud-ai-reference-library

[![links](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/links.yml/badge.svg)](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/links.yml)

A short list of repositories worth knowing for enterprise cloud, infrastructure, security and AI. Most come straight from the vendor or project that owns the technology.

**Jump to:** [Start here](#start-here) · [Architecture map](#architecture-map) · [AWS](#aws) · [Microsoft and Azure](#microsoft-and-azure) · [Google Cloud](#google-cloud) · [NVIDIA](#nvidia) · [VMware](#vmware) · [Nutanix, Citrix, Cisco, Dell and Oracle](#nutanix-citrix-cisco-dell-and-oracle) · [Claude and Copilot skills](#claude-and-copilot-skills) · [MCP](#mcp) · [Security](#security) · [Automation](#automation)

## Start here

| I want to | Go to |
|---|---|
| Set up a governed cloud foundation | [AWS](https://github.com/awslabs/landing-zone-accelerator-on-aws), [Azure](https://github.com/Azure/Azure-Landing-Zones) or [Google Cloud](https://github.com/terraform-google-modules/terraform-example-foundation) |
| Check a cloud account for security gaps | [Prowler](https://github.com/prowler-cloud/prowler) |
| Scan infrastructure code before deployment | [Checkov](https://github.com/bridgecrewio/checkov) or [Trivy](https://github.com/aquasecurity/trivy) |
| Harden VMware | [VCF security guidelines](https://github.com/vmware/vcf-security-and-compliance-guidelines) |
| Test an AI model or agent for weaknesses | [garak](https://github.com/NVIDIA/garak) or [PyRIT](https://github.com/microsoft/PyRIT) |
| Learn MCP | [Specification](https://github.com/modelcontextprotocol/modelcontextprotocol), then the [Python SDK](https://github.com/modelcontextprotocol/python-sdk) |

## Architecture map

Where each group of projects sits in a typical enterprise platform:

```mermaid
flowchart TB
    S[Security and policy<br/>Prowler, Checkov, Trivy, OPA, Sigma]
    A[AI agents and skills<br/>Agent Framework, ADK, AgentCore, Claude, Copilot]
    M[Tool access through MCP<br/>vendor MCP servers, registry, SDKs]
    C[Cloud foundation<br/>AWS, Azure, Google Cloud, Oracle landing zones]
    V[Private infrastructure<br/>VMware, Nutanix, Cisco, Dell, Citrix, NetScaler]
    G[Accelerated computing<br/>GPU Operator, DCGM, TensorRT-LLM]
    A --> M
    M --> C
    M --> V
    A --> G
    G --> C
    G --> V
    S -. checks .-> A
    S -. checks .-> C
    S -. checks .-> V
```

## AWS

- [landing-zone-accelerator-on-aws](https://github.com/awslabs/landing-zone-accelerator-on-aws): multi-account foundation with security controls
- [agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws): tools and skills for coding agents on AWS, successor to the AWS Labs MCP servers
- [amazon-bedrock-samples](https://github.com/aws-samples/amazon-bedrock-samples): examples for Amazon Bedrock
- [amazon-bedrock-agentcore-samples](https://github.com/awslabs/amazon-bedrock-agentcore-samples): examples for running agents on AgentCore
- [aws-customer-playbook-framework](https://github.com/aws-samples/aws-customer-playbook-framework): security incident response playbooks

## Microsoft and Azure

- [Azure-Landing-Zones](https://github.com/Azure/Azure-Landing-Zones): documentation for the Bicep and Terraform landing zones
- [bicep-registry-modules](https://github.com/Azure/bicep-registry-modules): Azure Verified Modules for Bicep
- [azure-policy](https://github.com/Azure/azure-policy): built-in policy definitions and samples
- [Azure-Sentinel](https://github.com/Azure/Azure-Sentinel): detections, hunting queries and playbooks
- [review-checklists](https://github.com/Azure/review-checklists): design review checklists
- [zerotrustassessment](https://github.com/microsoft/zerotrustassessment): read-only assessment of Microsoft 365 and Azure security settings (community project by Microsoft employees)
- [agent-framework](https://github.com/microsoft/agent-framework): framework for building agents and multi-agent workflows
- [CopilotStudioSamples](https://github.com/microsoft/CopilotStudioSamples): samples for Copilot Studio
- [finops-toolkit](https://github.com/microsoft/finops-toolkit): cost reporting and optimization

## Google Cloud

- [cloud-foundation-fabric](https://github.com/GoogleCloudPlatform/cloud-foundation-fabric): Terraform modules and landing zone blueprints
- [terraform-example-foundation](https://github.com/terraform-google-modules/terraform-example-foundation): example secure foundation
- [generative-ai](https://github.com/GoogleCloudPlatform/generative-ai): notebooks and samples for generative AI
- [adk-python](https://github.com/google/adk-python): Agent Development Kit

## NVIDIA

- [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails): programmable guardrails for language model applications
- [garak](https://github.com/NVIDIA/garak): vulnerability scanner for language models
- [GenerativeAIExamples](https://github.com/NVIDIA/GenerativeAIExamples): reference generative AI workflows
- [gpu-operator](https://github.com/NVIDIA/gpu-operator): manages GPU software on Kubernetes
- [dcgm-exporter](https://github.com/NVIDIA/dcgm-exporter): GPU metrics for Prometheus
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM): optimized model inference

## VMware

- [vcf-security-and-compliance-guidelines](https://github.com/vmware/vcf-security-and-compliance-guidelines): hardening and compliance guidance
- [terraform-provider-vsphere](https://github.com/vmware/terraform-provider-vsphere): manage vSphere with Terraform
- [govmomi](https://github.com/vmware/govmomi): Go library and the `govc` command line tool

## Nutanix, Citrix, Cisco, Dell and Oracle

- [terraform-provider-nutanix](https://github.com/nutanix/terraform-provider-nutanix) and [nutanix.ansible](https://github.com/nutanix/nutanix.ansible): automate Nutanix
- [terraform-provider-citrix](https://github.com/citrix/terraform-provider-citrix): manage Citrix with Terraform
- [ansible-collection-netscaleradc](https://github.com/netscaler/ansible-collection-netscaleradc): configure NetScaler ADC with Ansible
- [terraform-provider-intersight](https://github.com/CiscoDevNet/terraform-provider-intersight): manage Cisco Intersight, including UCS
- [iDRAC-Redfish-Scripting](https://github.com/dell/iDRAC-Redfish-Scripting): scripts for Dell server management
- [terraform-oci-core-landingzone](https://github.com/oci-landing-zones/terraform-oci-core-landingzone): landing zone for Oracle Cloud

## Claude and Copilot skills

- [enterprise-ops-skills](https://github.com/shankarajan/enterprise-ops-skills): my own review skills for infrastructure, security, AI and MCP
- [anthropics/skills](https://github.com/anthropics/skills): skills from Anthropic
- [github/awesome-copilot](https://github.com/github/awesome-copilot): community skills, agents and instructions for Copilot
- [microsoft/skills](https://github.com/microsoft/skills): Azure SDK and Microsoft Foundry
- [google/skills](https://github.com/google/skills): Google products, including Google Cloud
- [NVIDIA/skills](https://github.com/NVIDIA/skills): NVIDIA software
- [agentskills](https://github.com/agentskills/agentskills): the open Agent Skills specification
- [claude-code](https://github.com/anthropics/claude-code) and [claude-cookbooks](https://github.com/anthropics/claude-cookbooks): Claude Code, and worked examples for building with Claude

## MCP

- [modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol): the specification
- [python-sdk](https://github.com/modelcontextprotocol/python-sdk): build servers and clients in Python
- [registry](https://github.com/modelcontextprotocol/registry): registry of published servers
- [servers](https://github.com/modelcontextprotocol/servers): reference servers, meant for learning rather than production
- [microsoft/mcp](https://github.com/microsoft/mcp), [google/mcp](https://github.com/google/mcp) and [github-mcp-server](https://github.com/github/github-mcp-server): vendor servers
- [terraform-mcp-server](https://github.com/hashicorp/terraform-mcp-server): Terraform registry and workspaces

Review any server before you install it. The [mcp-server-review](https://github.com/shankarajan/enterprise-ops-skills/blob/main/skills/mcp-server-review/SKILL.md) skill can help.

## Security

- [prowler](https://github.com/prowler-cloud/prowler): cloud security assessment
- [checkov](https://github.com/bridgecrewio/checkov): scan infrastructure code
- [trivy](https://github.com/aquasecurity/trivy): scan containers, code and Kubernetes
- [ScubaGear](https://github.com/cisagov/ScubaGear): CISA's Microsoft 365 configuration assessment
- [sigma](https://github.com/SigmaHQ/sigma): detection rules that convert to many SIEM formats
- [PyRIT](https://github.com/microsoft/PyRIT): risk testing for generative AI
- [OWASP Top 10 for LLM applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications): common risks in AI applications

## Automation

- [opa](https://github.com/open-policy-agent/opa): policy as code
- [ansible](https://github.com/ansible/ansible): configuration and orchestration
- [spec-kit](https://github.com/github/spec-kit): spec-driven development with coding agents

## How this list works

- A repository is listed when it is official or widely used, and has a clear purpose.
- A weekly job checks that every GitHub link still works. It does not judge quality or detect archived projects.
- Being listed is not an endorsement. Check the license, maintenance and security of anything before you use it.

```text
cloud-ai-reference-library/
├── .github/workflows/links.yml  runs the link check weekly
├── tools/check_links.py         finds repositories that no longer exist
├── LICENSE
└── README.md                    the list
```

Run the check yourself with `python3 tools/check_links.py`. Something missing or out of date? Please [open an issue](https://github.com/shankarajan/cloud-ai-reference-library/issues).

## License and trademarks

The text and script here are [MIT licensed](LICENSE). This repository links to other projects and does not copy their code. Each has its own license.

This is an independent list, not affiliated with or endorsed by any vendor named here. Product names are trademarks of their owners.

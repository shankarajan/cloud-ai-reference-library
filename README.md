# cloud-ai-reference-library

[![links](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/links.yml/badge.svg)](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/links.yml)
[![daily](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/daily.yml/badge.svg)](https://github.com/shankarajan/cloud-ai-reference-library/actions/workflows/daily.yml)

More than 100 projects worth knowing for enterprise cloud, infrastructure, security and AI, in one place. Most come straight from the vendor or community that owns the technology.

**[See what was released this week](UPDATES.md)**, rebuilt automatically every day.

**Jump to:** [Start here](#start-here) · [Architecture map](#architecture-map) · [Vendor architecture guides](#vendor-architecture-guides) · [The list](#the-list) · [How it stays current](#how-it-stays-current) · [Rules for the list](#rules-for-the-list)

## Start here

| I want to | Go to |
|---|---|
| Set up a governed cloud foundation | [AWS](https://github.com/awslabs/landing-zone-accelerator-on-aws), [Azure](https://github.com/Azure/Azure-Landing-Zones) or [Google Cloud](https://github.com/terraform-google-modules/terraform-example-foundation) |
| Check a cloud account for security gaps | [Prowler](https://github.com/prowler-cloud/prowler) |
| Scan infrastructure code before deployment | [Checkov](https://github.com/bridgecrewio/checkov) or [Trivy](https://github.com/aquasecurity/trivy) |
| Harden VMware | [VCF security guidelines](https://github.com/vmware/vcf-security-and-compliance-guidelines) |
| Run AI on GPUs in Kubernetes | [GPU Operator](https://github.com/NVIDIA/gpu-operator) |
| Run AI on an NPU | [ONNX Runtime](https://github.com/microsoft/onnxruntime) |
| Test an AI model or agent for weaknesses | [garak](https://github.com/NVIDIA/garak) or [PyRIT](https://github.com/microsoft/PyRIT) |
| Learn MCP | [Specification](https://github.com/modelcontextprotocol/modelcontextprotocol), then the [Python SDK](https://github.com/modelcontextprotocol/python-sdk) |

## Architecture map

![Map of agent tools, MCP, cloud foundations, infrastructure and security projects](docs/architecture.svg)

Open and edit in draw.io: [architecture](https://app.diagrams.net/#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fshankarajan%2Fcloud-ai-reference-library%2Fmain%2Fdocs%2Farchitecture.drawio) · [workflow](https://app.diagrams.net/#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fshankarajan%2Fcloud-ai-reference-library%2Fmain%2Fdocs%2Fworkflow.drawio)

## Vendor architecture guides

| Vendor | Guide |
|---|---|
| AWS | [Well-Architected Framework and lenses](https://docs.aws.amazon.com/wellarchitected/), including generative and agentic AI |
| AWS | [Security Reference Architecture](https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/organizations-security.html) |
| Microsoft | [Azure landing zones](https://azure.github.io/Azure-Landing-Zones/) |
| Microsoft | [Safe deployment of Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/policy-safe-deployment-practices) |
| Google Cloud | [Well-Architected Framework](https://docs.cloud.google.com/architecture/framework), including AI and agentic AI |
| NVIDIA | [GPU sharing in Kubernetes](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html) and [Multi-Instance GPU](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/introduction.html) |
| VMware | [Live Site Recovery](https://techdocs.broadcom.com/us/en/vmware-cis/live-recovery/live-site-recovery/9-0/overview/overview-of-vmware-site-recovery-manager.html) |
| MCP | [Security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) |

## The list

[AWS](#aws) · [Microsoft and Azure](#microsoft-and-azure) · [Google Cloud](#google-cloud) · [NVIDIA and GPU](#nvidia-and-gpu) · [NPU and on-device AI](#npu-and-on-device-ai) · [VMware](#vmware) · [Nutanix, Citrix, Cisco, Dell and more](#nutanix-citrix-cisco-dell-and-more) · [Claude and Copilot](#claude-and-copilot) · [MCP](#mcp) · [Security](#security) · [Automation and operations](#automation-and-operations)

<!-- list:start -->
### AWS

- [awslabs/landing-zone-accelerator-on-aws](https://github.com/awslabs/landing-zone-accelerator-on-aws): Multi-account foundation with security controls
- [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws): Tools and skills for coding agents on AWS
- [aws/aws-cdk](https://github.com/aws/aws-cdk): Define infrastructure in code
- [aws/aws-cli](https://github.com/aws/aws-cli): Command line for AWS
- [aws/karpenter-provider-aws](https://github.com/aws/karpenter-provider-aws): Node scaling for Kubernetes on AWS
- [aws/eks-anywhere](https://github.com/aws/eks-anywhere): Run EKS on your own infrastructure
- [aws-ia/terraform-aws-eks-blueprints](https://github.com/aws-ia/terraform-aws-eks-blueprints): Terraform patterns for EKS
- [aws-powertools/powertools-lambda-python](https://github.com/aws-powertools/powertools-lambda-python): Good practices for Lambda functions
- [aws-samples/amazon-bedrock-samples](https://github.com/aws-samples/amazon-bedrock-samples): Examples for Amazon Bedrock
- [awslabs/amazon-bedrock-agentcore-samples](https://github.com/awslabs/amazon-bedrock-agentcore-samples): Examples for running agents on AgentCore
- [aws/bedrock-agentcore-sdk-python](https://github.com/aws/bedrock-agentcore-sdk-python): Python SDK for AgentCore
- [aws-samples/generative-ai-use-cases](https://github.com/aws-samples/generative-ai-use-cases): Sample generative AI applications
- [aws-samples/aws-customer-playbook-framework](https://github.com/aws-samples/aws-customer-playbook-framework): Security incident response playbooks

### Microsoft and Azure

- [Azure/Azure-Landing-Zones](https://github.com/Azure/Azure-Landing-Zones): Documentation for the Bicep and Terraform landing zones
- [Azure/Enterprise-Scale](https://github.com/Azure/Enterprise-Scale): Azure landing zone reference implementation
- [Azure/terraform-azurerm-avm-ptn-alz](https://github.com/Azure/terraform-azurerm-avm-ptn-alz): Verified Terraform module for landing zones
- [Azure/bicep](https://github.com/Azure/bicep): Language for Azure deployments
- [Azure/bicep-registry-modules](https://github.com/Azure/bicep-registry-modules): Azure Verified Modules for Bicep
- [Azure/azure-policy](https://github.com/Azure/azure-policy): Built-in policy definitions and samples
- [Azure/PSRule.Rules.Azure](https://github.com/Azure/PSRule.Rules.Azure): Test infrastructure code against Azure good practice
- [Azure/review-checklists](https://github.com/Azure/review-checklists): Design review checklists
- [Azure/AKS](https://github.com/Azure/AKS): Azure Kubernetes Service releases and roadmap
- [Azure/azure-dev](https://github.com/Azure/azure-dev): Azure Developer CLI
- [Azure/azure-cli](https://github.com/Azure/azure-cli): Command line for Azure
- [Azure/Azure-Sentinel](https://github.com/Azure/Azure-Sentinel): Detections, hunting queries and playbooks
- [microsoft/zerotrustassessment](https://github.com/microsoft/zerotrustassessment): Read-only Zero Trust assessment, a community project by Microsoft employees
- [microsoft/agent-framework](https://github.com/microsoft/agent-framework): Build agents and multi-agent workflows
- [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel): SDK for adding AI to applications
- [microsoft/CopilotStudioSamples](https://github.com/microsoft/CopilotStudioSamples): Samples for Copilot Studio
- [microsoft/finops-toolkit](https://github.com/microsoft/finops-toolkit): Cost reporting and optimization
- [PowerShell/PowerShell](https://github.com/PowerShell/PowerShell): Automation shell and language

### Google Cloud

- [GoogleCloudPlatform/cloud-foundation-fabric](https://github.com/GoogleCloudPlatform/cloud-foundation-fabric): Terraform modules and landing zone blueprints
- [terraform-google-modules/terraform-example-foundation](https://github.com/terraform-google-modules/terraform-example-foundation): Example secure foundation
- [GoogleCloudPlatform/accelerated-platforms](https://github.com/GoogleCloudPlatform/accelerated-platforms): Reference platforms for AI on Google Cloud
- [GoogleCloudPlatform/generative-ai](https://github.com/GoogleCloudPlatform/generative-ai): Notebooks and samples for generative AI
- [google/adk-python](https://github.com/google/adk-python): Agent Development Kit
- [google/adk-samples](https://github.com/google/adk-samples): Sample agents built with the kit
- [googleapis/genai-toolbox](https://github.com/googleapis/genai-toolbox): MCP server for databases
- [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli): Gemini in the terminal
- [google-gemini/cookbook](https://github.com/google-gemini/cookbook): Examples for the Gemini API

### NVIDIA and GPU

- [NVIDIA/gpu-operator](https://github.com/NVIDIA/gpu-operator): Manages GPU software on Kubernetes
- [NVIDIA/k8s-device-plugin](https://github.com/NVIDIA/k8s-device-plugin): Makes GPUs available to Kubernetes
- [NVIDIA/mig-parted](https://github.com/NVIDIA/mig-parted): Configure Multi-Instance GPU partitions
- [NVIDIA/nvidia-container-toolkit](https://github.com/NVIDIA/nvidia-container-toolkit): Use GPUs in containers
- [NVIDIA/dcgm-exporter](https://github.com/NVIDIA/dcgm-exporter): GPU metrics for Prometheus
- [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM): Optimized model inference
- [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo): Inference serving across many GPUs
- [ai-dynamo/aiperf](https://github.com/ai-dynamo/aiperf): Benchmark AI inference
- [triton-inference-server/server](https://github.com/triton-inference-server/server): Model inference server
- [vllm-project/vllm](https://github.com/vllm-project/vllm): Community inference engine
- [NVIDIA/GenerativeAIExamples](https://github.com/NVIDIA/GenerativeAIExamples): Reference generative AI workflows
- [NVIDIA-AI-Blueprints/rag](https://github.com/NVIDIA-AI-Blueprints/rag): Reference design for retrieval-augmented generation
- [NVIDIA/NeMo-Agent-Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit): Connect, profile and evaluate agents
- [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails): Programmable guardrails for language models
- [NVIDIA/garak](https://github.com/NVIDIA/garak): Vulnerability scanner for language models
- [NVIDIA/cuda-samples](https://github.com/NVIDIA/cuda-samples): Samples for CUDA developers

### NPU and on-device AI

- [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime): Run models on CPU, GPU and NPU
- [microsoft/foundry-local](https://github.com/microsoft/foundry-local): Run language models on your own device
- [microsoft/windowsappsdk](https://github.com/microsoft/windowsappsdk): Windows App SDK for desktop applications

### VMware

- [vmware/vcf-security-and-compliance-guidelines](https://github.com/vmware/vcf-security-and-compliance-guidelines): Hardening and compliance guidance
- [vmware/terraform-provider-vsphere](https://github.com/vmware/terraform-provider-vsphere): Manage vSphere with Terraform
- [vmware/terraform-provider-vcf](https://github.com/vmware/terraform-provider-vcf): Manage VMware Cloud Foundation with Terraform
- [vmware/govmomi](https://github.com/vmware/govmomi): Go library and the govc command line tool
- [ansible-collections/vmware.vmware](https://github.com/ansible-collections/vmware.vmware): Ansible content for VMware
- [ansible-collections/community.vmware](https://github.com/ansible-collections/community.vmware): Community Ansible modules for VMware
- [kubernetes-sigs/vsphere-csi-driver](https://github.com/kubernetes-sigs/vsphere-csi-driver): Kubernetes storage on vSphere

### Nutanix, Citrix, Cisco, Dell and more

- [nutanix/terraform-provider-nutanix](https://github.com/nutanix/terraform-provider-nutanix): Manage Nutanix with Terraform
- [nutanix/nutanix.ansible](https://github.com/nutanix/nutanix.ansible): Automate Nutanix with Ansible
- [nutanix-cloud-native/cluster-api-provider-nutanix](https://github.com/nutanix-cloud-native/cluster-api-provider-nutanix): Kubernetes clusters on Nutanix
- [citrix/terraform-provider-citrix](https://github.com/citrix/terraform-provider-citrix): Manage Citrix with Terraform
- [netscaler/ansible-collection-netscaleradc](https://github.com/netscaler/ansible-collection-netscaleradc): Configure NetScaler ADC with Ansible
- [netscaler/netscaler-k8s-ingress-controller](https://github.com/netscaler/netscaler-k8s-ingress-controller): NetScaler for Kubernetes traffic
- [CiscoDevNet/terraform-provider-intersight](https://github.com/CiscoDevNet/terraform-provider-intersight): Manage Cisco Intersight, including UCS
- [CiscoDevNet/ansible-intersight](https://github.com/CiscoDevNet/ansible-intersight): Ansible modules for Cisco Intersight
- [CiscoDevNet/terraform-provider-aci](https://github.com/CiscoDevNet/terraform-provider-aci): Manage Cisco ACI with Terraform
- [dell/dellemc-openmanage-ansible-modules](https://github.com/dell/dellemc-openmanage-ansible-modules): Manage Dell servers with Ansible
- [dell/iDRAC-Redfish-Scripting](https://github.com/dell/iDRAC-Redfish-Scripting): Scripts for Dell server management
- [HewlettPackard/oneview-python](https://github.com/HewlettPackard/oneview-python): Python SDK for HPE OneView
- [NetApp/trident](https://github.com/NetApp/trident): Kubernetes storage for NetApp
- [oracle/terraform-provider-oci](https://github.com/oracle/terraform-provider-oci): Manage Oracle Cloud with Terraform
- [oci-landing-zones/terraform-oci-core-landingzone](https://github.com/oci-landing-zones/terraform-oci-core-landingzone): Landing zone for Oracle Cloud

### Claude and Copilot

- [anthropics/skills](https://github.com/anthropics/skills): Skills from Anthropic
- [anthropics/claude-code](https://github.com/anthropics/claude-code): Claude in the terminal
- [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks): Worked examples for building with Claude
- [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action): Claude in GitHub Actions
- [github/copilot-cli](https://github.com/github/copilot-cli): GitHub Copilot in the terminal
- [github/copilot-sdk](https://github.com/github/copilot-sdk): Build with GitHub Copilot
- [github/awesome-copilot](https://github.com/github/awesome-copilot): Community skills, agents and instructions for Copilot
- [github/spec-kit](https://github.com/github/spec-kit): Spec-driven development with coding agents
- [agentskills/agentskills](https://github.com/agentskills/agentskills): The open Agent Skills specification
- [microsoft/skills](https://github.com/microsoft/skills): Skills for Azure SDK and Microsoft Foundry
- [google/skills](https://github.com/google/skills): Skills for Google products, including Google Cloud
- [NVIDIA/skills](https://github.com/NVIDIA/skills): Skills for NVIDIA software

### MCP

- [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol): The specification
- [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk): Build servers and clients in Python
- [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk): Build servers and clients in TypeScript
- [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk): Build servers and clients in C#
- [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector): Test and debug servers
- [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry): Registry of published servers
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers): Reference servers, meant for learning rather than production
- [microsoft/mcp](https://github.com/microsoft/mcp): Microsoft servers
- [google/mcp](https://github.com/google/mcp): Google servers
- [github/github-mcp-server](https://github.com/github/github-mcp-server): GitHub server
- [hashicorp/terraform-mcp-server](https://github.com/hashicorp/terraform-mcp-server): Terraform registry and workspaces
- [oracle/mcp](https://github.com/oracle/mcp): Oracle servers
- [docker/mcp-gateway](https://github.com/docker/mcp-gateway): Run servers in containers behind a gateway

### Security

- [prowler-cloud/prowler](https://github.com/prowler-cloud/prowler): Cloud security assessment
- [bridgecrewio/checkov](https://github.com/bridgecrewio/checkov): Scan infrastructure code
- [aquasecurity/trivy](https://github.com/aquasecurity/trivy): Scan containers, code and Kubernetes
- [cisagov/ScubaGear](https://github.com/cisagov/ScubaGear): CISA assessment for Microsoft 365
- [cisagov/ScubaGoggles](https://github.com/cisagov/ScubaGoggles): CISA assessment for Google Workspace
- [SigmaHQ/sigma](https://github.com/SigmaHQ/sigma): Detection rules that convert to many SIEM formats
- [falcosecurity/falco](https://github.com/falcosecurity/falco): Runtime threat detection
- [microsoft/PyRIT](https://github.com/microsoft/PyRIT): Risk testing for generative AI
- [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications): Common risks in AI applications
- [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries): Short security guides
- [OWASP/ASVS](https://github.com/OWASP/ASVS): Application security requirements
- [ossf/scorecard](https://github.com/ossf/scorecard): Check the security practices of open source projects
- [sigstore/cosign](https://github.com/sigstore/cosign): Sign and verify software
- [anchore/syft](https://github.com/anchore/syft): List what is inside software
- [ComplianceAsCode/content](https://github.com/ComplianceAsCode/content): Security baselines for operating systems
- [wazuh/wazuh](https://github.com/wazuh/wazuh): Security monitoring platform

### Automation and operations

- [hashicorp/terraform](https://github.com/hashicorp/terraform): Infrastructure as code
- [opentofu/opentofu](https://github.com/opentofu/opentofu): Open source infrastructure as code
- [ansible/ansible](https://github.com/ansible/ansible): Configuration and orchestration
- [open-policy-agent/opa](https://github.com/open-policy-agent/opa): Policy as code
- [kyverno/kyverno](https://github.com/kyverno/kyverno): Policy for Kubernetes
- [hashicorp/vault](https://github.com/hashicorp/vault): Secrets management
- [hashicorp/packer](https://github.com/hashicorp/packer): Build machine images
- [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes): Container orchestration
- [argoproj/argo-cd](https://github.com/argoproj/argo-cd): GitOps delivery for Kubernetes
- [vmware-tanzu/velero](https://github.com/vmware-tanzu/velero): Kubernetes backup and migration
- [prometheus/prometheus](https://github.com/prometheus/prometheus): Metrics and alerting
- [grafana/grafana](https://github.com/grafana/grafana): Dashboards
- [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector): Collect traces, metrics and logs
- [infracost/infracost](https://github.com/infracost/infracost): Cost estimates for infrastructure code
- [opencost/opencost](https://github.com/opencost/opencost): Kubernetes cost monitoring
<!-- list:end -->

## My own projects

| Area | Project |
|---|---|
| AWS | [aws-security-guardrails](https://github.com/shankarajan/aws-security-guardrails) |
| Azure | [azure-policy-guardrails](https://github.com/shankarajan/azure-policy-guardrails) |
| VMware | [vmware-migration-readiness](https://github.com/shankarajan/vmware-migration-readiness) |
| GPU, NPU and tokens | [ai-capacity-planner](https://github.com/shankarajan/ai-capacity-planner) |
| AI agents | [agent-ops-guardrails](https://github.com/shankarajan/agent-ops-guardrails) |
| Claude and Copilot | [enterprise-ops-skills](https://github.com/shankarajan/enterprise-ops-skills) |
| Disaster recovery | [dr-readiness-kit](https://github.com/shankarajan/dr-readiness-kit) |

## How it stays current

![How the list stays current, as a flowchart](docs/workflow.svg)

The job records facts only: project, version and date. It does not summarize release notes or recommend upgrades. A second job checks that every GitHub link works, weekly and on each change.

## Rules for the list

| | |
|---|---|
| **Added when** | It is official or widely used, has a clear purpose and is maintained |
| **Removed when** | It is archived, abandoned or replaced |
| **Not included** | Paid placement, copies of other projects, anything I cannot describe in one line |

Being listed is not an endorsement. Check the license, maintenance and security of anything before you use it. The [mcp-server-review](https://github.com/shankarajan/enterprise-ops-skills/blob/main/skills/mcp-server-review/SKILL.md) skill helps with MCP servers.

To suggest a project, add one line to `catalog.csv` and open a pull request. Run `python3 tools/update.py --offline` to rebuild the list.

## File tree

```text
cloud-ai-reference-library/
├── .github/workflows/
│   ├── daily.yml            publishes new releases every day
│   └── links.yml            checks every link
├── catalog.csv              the source of the list
├── docs/               diagrams, as images and editable draw.io files
├── tools/
│   ├── check_links.py
│   └── update.py
├── UPDATES.md               releases from the last 7 days
└── LICENSE
```

## License and trademarks

The text and scripts here are [MIT licensed](LICENSE). This repository links to other projects and does not copy their code. Each has its own license.

This is an independent list, not affiliated with or endorsed by any vendor named here. Diagrams were made with draw.io. Product names and icons belong to their owners.

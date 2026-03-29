# soreky-fixtures

Test assets repository for the **soreky** E2E scanner testing tool.

This repository contains scannable source code, configuration files, and infrastructure-as-code templates organized by scanner type. It is designed to be onboarded to a CAS tenant and scanned using the `soreky` CLI tool.

## Structure

```
soreky-fixtures/
├── iac/                    # Infrastructure-as-Code files
│   ├── terraform/          # Terraform configurations
│   ├── kubernetes/         # Kubernetes manifests
│   ├── cloudformation/     # AWS CloudFormation templates
│   └── docker/             # Dockerfiles
├── sca/                    # Software Composition Analysis
│   ├── npm/                # Node.js package files
│   ├── python/             # Python requirements
│   ├── java/               # Maven POM files
│   └── go/                 # Go module files
├── secrets/                # Files containing test secrets
├── sast/                   # Source code for SAST scanning
├── cicd/                   # CI/CD pipeline configurations
├── deppy/                  # Dependency analysis files
├── cimatch/                # CI/CD pipeline matching tests
└── githistory/             # Files with secrets in git history
```

## Usage

This repository is used by the `soreky` tool in the CAS monorepo:

```bash
# Install soreky and clone this repo
soreky install

# Onboard to your tenant
soreky onboard

# Run E2E scans
soreky scan
```

## Important

⚠️ **This repository intentionally contains vulnerable code, insecure configurations, and test secrets.**
These are used for testing scanner detection capabilities. Do NOT use any of these patterns in production code.

## Adding New Test Cases

To add test cases for a scanner:

1. Create a new directory under the appropriate scanner category
2. Add files that should trigger findings
3. Run `soreky scan` to verify detection
4. The scan results will be saved as snapshots in the soreky tool

## Related

- [soreky CLI tool](../cas-2/dev-tools/typescript/soreky/) - The E2E scanner testing CLI
- [CAS monorepo](../cas-2/) - The main CAS repository

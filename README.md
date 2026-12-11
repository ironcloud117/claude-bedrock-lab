# Claude on Amazon Bedrock — setup lab

Hands-on lab: call Anthropic Claude on Amazon Bedrock from a dedicated AWS account, with least-privilege access and EU data residency.

## Result

A Python script (`first_reply.py`) sends a prompt to **Claude Sonnet 4.6** through the `bedrock-runtime` endpoint, using the EU cross-region inference profile `eu.anthropic.claude-sonnet-4-6` from `eu-west-1`.

## Design choices

| Choice | Decision | Why |
|---|---|---|
| Account | Dedicated lab account in AWS Organizations | Isolate spend and permissions from other workloads |
| Access | IAM Identity Center permission set, 1h session | Short-lived credentials, no access keys |
| Permissions | Inline policy: `InvokeModel` on one model, EU only | Least privilege; Marketplace permissions removed after subscription |
| Region | `eu-west-1` + `eu.` inference profile | Keep inference inside the EU |
| Endpoint | `bedrock-runtime` instead of `bedrock-mantle` | Mantle did not offer this model in the region |

## Access gates for a third-party model on Bedrock

1. IAM permission to invoke the model
2. Anthropic use-case form, submitted once per account
3. AWS Marketplace agreement for the model
4. Model availability for the account
5. Model availability on the chosen endpoint and region

Most early errors came from gate 2: the form had never been submitted, even though the account looked authorized.

## Repository content

- `iam/bedrock-invoke-sonnet46-eu-policy.json`: inline policy of the lab permission set
- `first_reply.py`: first call with the Anthropic Python SDK (`AnthropicBedrock` client)

## Run

```bash
aws sso login --profile <your-profile>
export AWS_PROFILE=<your-profile>
python first_reply.py
```

## Cost

A few cents: on-demand pricing per token, no fixed cost. The first call used 10 input and 20 output tokens.

## Next

Follow-up labs: Bedrock console and Playground, FinOps use cases (invoice allocation by cost center, FOCUS data with Athena), then agents.
---
type: reference
subtype: tabular
name: tool-doc-orchestrator
category: tool
tags: [mcp, tool, workflow]
aliases: [orchestrate documentation workflow, doc pipeline, coordinate documentation updates, documentation maintenance, wire up readme jobs, wire up readme tasks, wire up readme flow, wire up doc pipeline, readme jobs as one, readme tasks back-to-back, readme jobs across repo, readme tasks across repo, readme jobs across modules, run readme tasks, run readme jobs, reference material jobs, reference material tasks, tasks in sequence, jobs in sequence, readme pipeline, documentation flow, documentation sequence, chain doc tasks, sequence doc jobs]
source: src/attune/mcp/tool_schemas.py
---

# Reference: Tool: Doc Orchestrator

End-to-end documentation maintenance: scout gaps, prioritize, generate, and update docs.

**Group:** workflow

## Parameters

| Parameter | Type | Description | Constraints | Default |
| --------- | ---- | ----------- | ----------- | ------- |
| `path` | string | Project root path |  | . |

## Usage

`doc_orchestrator()`

## Related Topics
- **Reference**: Tool: Security Audit — Run security audit workflow on codebase. Detects vulnerabili...
- **Reference**: Tool: Bug Predict — Run bug prediction workflow. Analyzes code patterns and pred...
- **Reference**: Tool: Code Review — Run code review workflow. Provides comprehensive code qualit...

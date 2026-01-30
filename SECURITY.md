# Security Policy

This document outlines security practices for the Blender MCP project, implementing requirements from `ai-coding-security-policy.md`.

## Security Controls

### Input Validation

All user inputs are validated and sanitized before processing:

- **Object names**: Sanitized to prevent injection attacks (see `blender_mcp/security.py`)
- **File paths**: Validated to prevent path traversal attacks
- **3D coordinates**: Validated for reasonable ranges
- **Search text**: Sanitized and length-limited to prevent DoS

### API Key Handling

- **No hardcoded keys**: All API keys are user-provided via Blender addon settings
- **Secure storage**: Keys stored in Blender scene properties (Blender's responsibility)
- **No logging**: API keys are never logged in full (only first 5 characters for debugging)

### Code Execution

- **Blender code execution**: Limited to Blender's Python environment
- **No shell execution**: Never uses `shell=True` or similar dangerous patterns
- **Parameterized commands**: All commands use structured data, not string concatenation

### Path Security

- **Path validation**: File paths are validated to prevent traversal (`../`, `~`, etc.)
- **Allowlist-based**: Only allowed file formats and operations are permitted

## Security Checklist

Before deploying or sharing code:

- [ ] No hardcoded API keys or secrets
- [ ] All user inputs validated
- [ ] Path traversal prevented
- [ ] No `shell=True` or similar patterns
- [ ] No SQL string concatenation (if applicable)
- [ ] Security tests pass

## Reporting Security Issues

If you discover a security vulnerability, please report it responsibly. Do not open public issues for security vulnerabilities.

## Compliance

This project follows:
- `ai-coding-security-policy.md` - AI coding security requirements
- `ai-usage-policy.md` - AI tool usage guidelines
- `development-environment-policy.md` - Development environment standards


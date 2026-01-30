# Policy Compliance

This repository complies with the following policies:

## Development Environment Policy

- **Location**: Repository is in `~/learning-repos/ai/mcp/blender-mcp/` (compliant for learning repos)
- **Naming**: Uses lowercase with hyphens (`blender-mcp`) ✓
- **Structure**: Proper Python package structure with `src/` layout ✓

## AI Usage Policy

- **`.cursorrules`**: Configured with sandbox restrictions and workflow guidelines ✓
- **`.claudeignore`**: Configured to exclude build artifacts and large files ✓
- **Diff-first workflow**: Changes are reviewed before applying ✓
- **Small patches**: Max 200 lines per iteration ✓

## AI Coding Security Policy

### Section 5.3: Output Sanitization ✓

- **Input validation**: All user inputs validated via `blender_mcp/security.py`
- **Path traversal prevention**: File paths sanitized and validated
- **Command execution**: Uses parameterized commands, no shell injection
- **Object name sanitization**: Prevents injection attacks

### Section 10.1: Pre-Commit Gates ✓

- **`.pre-commit-config.yaml`**: Configured with:
  - TruffleHog for secret scanning
  - Bandit for Python security checks
  - Custom hooks for dangerous patterns (`shell=True`, `eval()`, etc.)

### Section 11: Verification Gates ✓

- **Security validation**: `SECURITY.md` documents security practices
- **Input validation**: All MCP tools validate inputs
- **Error handling**: Security errors are logged and returned safely

## Security Implementation

### Security Module (`src/blender_mcp/security.py`)

Implements:
- `sanitize_object_name()` - Prevents injection in object names
- `sanitize_file_path()` - Prevents path traversal
- `validate_location()` - Validates 3D coordinates
- `validate_rotation()` - Validates rotation values
- `validate_scale()` - Validates scale factors
- `sanitize_search_text()` - Prevents DoS via long search strings
- `validate_object_type()` - Allowlist-based object type validation

### Applied Security Controls

All MCP tools now include:
1. Input validation before processing
2. Sanitization of user-provided strings
3. Path validation for file operations
4. Security error handling with proper logging

## Compliance Checklist

- [x] `.cursorrules` file created
- [x] `.claudeignore` file created
- [x] Security validation module implemented
- [x] Input sanitization added to all tools
- [x] Pre-commit hooks configured
- [x] Security documentation added
- [x] No hardcoded secrets
- [x] Path traversal prevention
- [x] Command injection prevention

## Notes

- This is a **learning repository** located in `~/learning-repos/`
- API keys are user-provided via Blender addon (not hardcoded)
- All security controls follow `ai-coding-security-policy.md` requirements


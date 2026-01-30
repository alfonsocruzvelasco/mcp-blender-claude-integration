# Learning Notes

This directory contains learning notes written from a learner's perspective to help understand how Blender MCP works.

## Notes Overview

### [Architecture Notes](architecture-notes.md)
**Understanding the system structure**

Covers:
- System architecture and component breakdown
- How MCP server, Blender addon, and security module work together
- Key design decisions and why they were made
- File structure and organization
- Common patterns and future improvements

**Best for:** Understanding how everything fits together

### [MCP Flow Diagram](mcp-flow-diagram.md)
**Understanding the data flow**

Covers:
- High-level flow diagrams
- Detailed step-by-step tool call flow
- MCP protocol details
- Socket protocol details
- Error handling flow
- Connection lifecycle
- Debugging strategies

**Best for:** Understanding how requests flow through the system

### [Claude Integration Notes](claude-integration-notes.md)
**How to use Blender MCP with Claude/Cursor**

Covers:
- Configuration for Cursor and Claude Desktop
- How Claude uses MCP tools
- Effective prompting strategies
- Common patterns and workflows
- Troubleshooting integration issues
- Best practices for collaboration

**Best for:** Learning how to effectively use the system with AI assistants

## Reading Order

**If you're new to the project:**
1. Start with **Architecture Notes** - understand the big picture
2. Then **MCP Flow Diagram** - see how data flows
3. Finally **Claude Integration Notes** - learn to use it

**If you want to use it immediately:**
1. Start with **Claude Integration Notes** - get it working
2. Then **MCP Flow Diagram** - understand what's happening
3. Finally **Architecture Notes** - dive deeper

**If you're debugging:**
1. Check **MCP Flow Diagram** - trace the flow
2. Check **Architecture Notes** - understand components
3. Check **Claude Integration Notes** - verify configuration

## Quick Reference

### Key Concepts

- **MCP Protocol:** JSON-RPC over stdio for tool calling
- **Socket Protocol:** JSON over TCP for Blender communication
- **Security Layer:** Input validation before processing
- **FastMCP:** Framework for building MCP servers
- **Blender Addon:** Runs inside Blender, executes commands

### Important Files

- `src/blender_mcp/server.py` - MCP server implementation
- `src/blender_mcp/security.py` - Security validation
- `addon.py` - Blender addon (socket server)

### Common Questions

**Q: How does data flow from Cursor to Blender?**
A: See [MCP Flow Diagram](mcp-flow-diagram.md) - "Detailed Tool Call Flow"

**Q: Why is there a security layer?**
A: See [Architecture Notes](architecture-notes.md) - "Security Module" section

**Q: How do I configure Cursor?**
A: See [Claude Integration Notes](claude-integration-notes.md) - "Configuration" section

**Q: What tools are available?**
A: See main [README.md](../README.md) or run `chat_client.py`

## Contributing Notes

These notes are written from a learner's perspective. If you find:
- Errors or outdated information
- Missing explanations
- Unclear sections

Please update the notes to help future learners!

## Related Documentation

- [README.md](../README.md) - Project overview
- [EXAMPLES.md](../EXAMPLES.md) - Modeling examples
- [TESTING.md](../TESTING.md) - Testing guide
- [SECURITY.md](../SECURITY.md) - Security practices
- [COMPLIANCE.md](../COMPLIANCE.md) - Policy compliance


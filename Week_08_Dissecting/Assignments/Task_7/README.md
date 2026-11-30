# Task 7: GCD MCP server

A local stdio MCP server exposing one tool, `gcd(a, b)`, using the official
[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.x).
The SDK handles tool discovery, validation, and MCP communication.
The calculation uses Python's `math.gcd`.

## Setup

Run in this folder with Python 3.11+:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Connect Codex

Run in this folder after setup:

```powershell
$taskDirectory = (Get-Location).Path
codex mcp add task7-gcd -- "$taskDirectory\.venv\Scripts\python.exe" "$taskDirectory\server.py"
codex mcp get task7-gcd
```

Start a new Codex session if the tool does not appear in the current session.
Ask: `Use the task7-gcd MCP tool to calculate the GCD of 48 and 18.`
The expected result is `6`. Save the assistant's actual tool call and result
as demonstration evidence for the assignment.

Codex starts the server automatically. Running `server.py` directly waits for
MCP messages on stdin; it is not an interactive calculator. Do not print ordinary
messages to stdout in the server, because stdout carries the MCP protocol.

## Verify over MCP

```powershell
.\.venv\Scripts\python.exe test_server.py
```

This client launches the server, initializes an MCP session, discovers the single
tool, and invokes it. It checks ordinary, negative, zero, and coprime inputs,
plus rejection of fractional, string, and boolean inputs. No credentials or
network connection are needed after dependencies are installed. This check is
separate from demonstrating an assistant's native MCP tool invocation.

The result is always nonnegative; `gcd(0, n)` is `abs(n)`, and `gcd(0, 0)` is `0`.

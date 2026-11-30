"""Exercise discovery, calculation, and validation through the MCP protocol."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
    )
    async with stdio_client(parameters) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["gcd"]
            for a, b, expected in [(48, 18, 6), (-48, 18, 6), (0, 15, 15), (0, 0, 0), (17, 13, 1)]:
                result = await session.call_tool("gcd", {"a": a, "b": b})
                assert not result.isError, result
                assert result.structuredContent == {"result": expected}, result
                print(f"gcd({a}, {b}) = {expected}")
            for invalid in [1.5, "48", True]:
                result = await session.call_tool("gcd", {"a": invalid, "b": 18})
                assert result.isError, result
            print("PASS: one tool discovered; calculations and invalid inputs checked through MCP.")


if __name__ == "__main__":
    asyncio.run(main())

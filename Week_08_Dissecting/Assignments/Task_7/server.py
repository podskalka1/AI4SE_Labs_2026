"""Local MCP server exposing a greatest common divisor tool over stdio."""

import math

from mcp.server.fastmcp import FastMCP 
from pydantic import StrictInt


mcp = FastMCP("GCD Calculator")


@mcp.tool()
def gcd(a: StrictInt, b: StrictInt) -> int:
    """Return the nonnegative greatest common divisor of two integers.

    Negative inputs are allowed. gcd(a, 0) equals abs(a), and gcd(0, 0)
    returns 0. Fractions, strings, and booleans are rejected.
    """
    return math.gcd(a, b)


if __name__ == "__main__":
    mcp.run(transport="stdio")

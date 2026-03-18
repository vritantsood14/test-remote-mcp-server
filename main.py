from os import name
from fastmcp import FastMCP
import random
import json
mcp=FastMCP("calculator")

@mcp.tool()
def add(a:int,b:int)->int:
    """Add two numbers
    
    Args:
        a: The first number
        b: The second number
    Returns:
        The sum of the two numbers
    """
    return a+b

@mcp.tool()
def random_number(minVal: int=1, maxVal: int=100)->int:
    """Generate a random number
    
    Args:
        minVal: The minimum value of the random number
        maxVal: The maximum value of the random number
    Returns:
        A random number between minVal and maxVal
    """
    return random.randint(minVal, maxVal)

@mcp.resource("info://server")
def server_info()->str:
    """Get information about the server"""
    info={
        "name":"Simple Calculator Server",
        "version":"1.0.0",
        "description":"A basic mcp server with  math tools",
        "tools":["add","random_number"],
        "author":"Your Name",
    }
    return json.dumps(info,indent=2)

if name=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)       
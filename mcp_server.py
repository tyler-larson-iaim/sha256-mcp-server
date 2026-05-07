import hashlib
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SHA-256 Tools")


class SHA256:
    def __init__(self):
        self.hash_map = {}


    def hash(self, text: str) -> str:
        '''Creates a SHA-256 hash of the input string.'''
        return hashlib.sha256(text.encode('utf-8')).hexdigest()


    def add(self, text: str):
        '''adds a given string and its hashed value to the hash map.'''

        # check if the string is already hashed
        if text in self.hash_map.values():
            return "Error: This string is already hashed."

        # add string & hash to hash map
        hash_value = self.hash(text)
        self.hash_map[hash_value] = text
        return 'success! hash: ' + hash_value


    def get(self, hash: str) -> str:
        '''if exsists in the hash map, returns the original string associated with the given hash.'''

        if hash in self.hash_map.keys(): # if the hash exists in the hash map, return original string
            return self.hash_map[hash]
        
        else: # if the hash does not exist in the hash map, return error message
            return "ERROR: Hash not found"

sha256 = SHA256()

# --- MCP Tools (replaces your FastAPI endpoints) ---

@mcp.tool()
def hash_string(text: str) -> str:
    """Generate a SHA-256 hash of a string without storing it."""
    return sha256.hash(text)

@mcp.tool()
def add_string(text: str) -> str:
    """Hash a string and store it in memory for later lookup."""
    return sha256.add(text)

@mcp.tool()
def get_string(hash: str) -> str:
    """Look up the original string by its SHA-256 hash."""
    return sha256.get(hash)

if __name__ == "__main__":
    mcp.run(transport="sse")
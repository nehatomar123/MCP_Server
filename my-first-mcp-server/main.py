from mcp.server.fastmcp import FastMCP
from typing import List

# -----------------------------
# In-memory mock database
# -----------------------------
# Each employee starts with some leave balance and history
employee_leaves = {
    "E001": {
        "balance": 18,
        "history": ["2024-12-25", "2025-01-01"]
    },
    "E002": {
        "balance": 20,
        "history": []
    }
}

# -----------------------------
# Create MCP Server
# -----------------------------
mcp = FastMCP("LeaveManager")

# -----------------------------
# Tool: Check Leave Balance
# -----------------------------
@mcp.tool()
def get_leave_balance(employee_id: str) -> str:
    """
    Check how many leave days are left for the employee
    """
    data = employee_leaves.get(employee_id)
    if data:
        return f"{employee_id} has {data['balance']} leave days remaining."
    return "Employee ID not found."

# -----------------------------
# Tool: Apply for Leave
# -----------------------------
@mcp.tool()
def apply_leave(employee_id: str, leave_dates: List[str]) -> str:
    """
    Apply leave for specific dates
    Example leave_dates: ["2025-04-17", "2025-04-18"]
    """
    if employee_id not in employee_leaves:
        return "Employee ID not found."

    requested_days = len(leave_dates)
    available_balance = employee_leaves[employee_id]["balance"]

    if requested_days > available_balance:
        return (
            f"Insufficient leave balance. "
            f"Available: {available_balance}, Requested: {requested_days}"
        )

    # Deduct balance
    employee_leaves[employee_id]["balance"] -= requested_days

    # Add to history
    employee_leaves[employee_id]["history"].extend(leave_dates)

    return (
        f"Leave applied for {requested_days} day(s). "
        f"Remaining balance: {employee_leaves[employee_id]['balance']}."
    )

# -----------------------------
# Tool: Get Leave History
# -----------------------------
@mcp.tool()
def get_leave_history(employee_id: str) -> str:
    """
    Get leave history for the employee
    """
    data = employee_leaves.get(employee_id)
    if data:
        history = ", ".join(data["history"]) if data["history"] else "No leaves taken."
        return f"Leave history for {employee_id}: {history}"
    return "Employee ID not found."

# -----------------------------
# Resource: Greeting
# -----------------------------
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """
    Get a personalized greeting
    """
    return f"Hello, {name}! How can I assist you with leave management today?"

# -----------------------------
# Run MCP Server
# -----------------------------
if __name__ == "__main__":
    mcp.run()

#!/usr/bin/env python3
"""
Fetch all JIRA tickets assigned to current user.
"""

import sys
from pathlib import Path

# Add the jira-integration scripts to path
jira_scripts_path = Path(__file__).parent.parent / ".claude" / "skills" / "jira-integration" / "scripts"
sys.path.insert(0, str(jira_scripts_path))

from jira_client import JiraClient

def main():
    try:
        # Initialize JIRA client (will load from .env in current directory)
        client = JiraClient()

        print("Fetching your JIRA tickets...\n")
        print("=" * 80)

        # Get current user info
        user_info = client.get_current_user()
        print(f"Logged in as: {user_info['displayName']} ({user_info['emailAddress']})")
        print("=" * 80)
        print()

        # Fetch all tickets assigned to current user
        issues = client.get_my_tickets()

        if not issues:
            print("No tickets found assigned to you.")
            return

        print(f"Found {len(issues)} ticket(s) assigned to you:\n")

        for issue in issues:
            key = issue["key"]
            summary = issue["fields"]["summary"]
            status = issue["fields"]["status"]["name"]
            priority = issue["fields"].get("priority", {})
            priority_name = priority.get("name", "None") if priority else "None"
            updated = issue["fields"].get("updated", "Unknown")

            print(f"[{key}]")
            print(f"  Summary:  {summary}")
            print(f"  Status:   {status}")
            print(f"  Priority: {priority_name}")
            print(f"  Updated:  {updated}")
            print(f"  URL:      {client.jira_url}/browse/{key}")
            print("-" * 80)
            print()

    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("\nMake sure your .env file contains:")
        print("  JIRA_URL=https://yourcompany.atlassian.net")
        print("  JIRA_EMAIL=your.email@company.com")
        print("  JIRA_API_TOKEN=your_api_token")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

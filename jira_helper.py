#!/usr/bin/env python3
"""
Quick Jira Helper Script
Uses the jira_client from the skills directory
"""

import sys
import os
from pathlib import Path

# Add skills directory to path
skills_dir = Path(__file__).parent.parent / '.claude' / 'skills' / 'jira-integration' / 'scripts'
sys.path.insert(0, str(skills_dir))

from jira_client import JiraClient


def main():
    """Main function to interact with Jira."""

    # Initialize client (uses .env credentials)
    try:
        jira = JiraClient()
        print("✓ Connected to Jira successfully!")
        print(f"  URL: {jira.jira_url}")
        print(f"  Email: {jira.email}\n")
    except Exception as e:
        print(f"✗ Failed to connect: {e}")
        return

    # Show menu
    print("=" * 60)
    print("JIRA Integration Helper")
    print("=" * 60)
    print()
    print("Available Commands:")
    print()
    print("1. List assigned tasks")
    print("   python jira_helper.py list")
    print()
    print("2. Get task description")
    print("   python jira_helper.py desc TASK-123")
    print()
    print("3. Change task status")
    print("   python jira_helper.py status TASK-123 'In Progress'")
    print()
    print("4. Add comment")
    print("   python jira_helper.py comment TASK-123 'Your comment here'")
    print()
    print("5. Assign task")
    print("   python jira_helper.py assign TASK-123 user@example.com")
    print()
    print("=" * 60)

    if len(sys.argv) < 2:
        print("\nUsage: python jira_helper.py <command> [args]")
        return

    command = sys.argv[1].lower()

    try:
        if command == "list":
            # List assigned tasks
            print("\nFetching your assigned tasks...")
            issues = jira.search_issues("assignee = currentUser() AND resolution = Unresolved")

            if not issues:
                print("No tasks assigned to you.")
                return

            print(f"\nFound {len(issues)} tasks:\n")
            for issue in issues:
                print(f"  {issue['key']}: {issue['fields']['summary']}")
                print(f"    Status: {issue['fields']['status']['name']}")
                print(f"    Priority: {issue['fields']['priority']['name'] if issue['fields'].get('priority') else 'None'}")
                print()

        elif command == "desc" and len(sys.argv) >= 3:
            # Get task description
            issue_key = sys.argv[2]
            print(f"\nFetching {issue_key}...")
            issue = jira.get_issue(issue_key)

            print(f"\n{'='*60}")
            print(f"Issue: {issue['key']}")
            print(f"{'='*60}")
            print(f"Summary: {issue['fields']['summary']}")
            print(f"Status: {issue['fields']['status']['name']}")
            print(f"Priority: {issue['fields']['priority']['name'] if issue['fields'].get('priority') else 'None'}")
            print(f"Assignee: {issue['fields']['assignee']['displayName'] if issue['fields'].get('assignee') else 'Unassigned'}")
            print(f"\nDescription:")
            print(issue['fields'].get('description', 'No description'))
            print(f"{'='*60}\n")

        elif command == "status" and len(sys.argv) >= 4:
            # Change status
            issue_key = sys.argv[2]
            new_status = ' '.join(sys.argv[3:])
            print(f"\nChanging {issue_key} status to '{new_status}'...")
            jira.transition_issue(issue_key, new_status)
            print("✓ Status updated successfully!")

        elif command == "comment" and len(sys.argv) >= 4:
            # Add comment
            issue_key = sys.argv[2]
            comment_text = ' '.join(sys.argv[3:])
            print(f"\nAdding comment to {issue_key}...")
            jira.add_comment(issue_key, comment_text)
            print("✓ Comment added successfully!")

        elif command == "assign" and len(sys.argv) >= 4:
            # Assign task
            issue_key = sys.argv[2]
            assignee_email = sys.argv[3]
            print(f"\nAssigning {issue_key} to {assignee_email}...")

            # Find user by email
            user = jira.find_user_by_email(assignee_email)
            if not user:
                print(f"✗ User not found: {assignee_email}")
                return

            # Assign issue
            jira.assign_issue(issue_key, user)
            print(f"✓ Task assigned to {assignee_email} successfully!")

        else:
            print("\n✗ Invalid command or missing arguments")
            print("Run without arguments to see usage")

    except Exception as e:
        print(f"\n✗ Error: {e}")


if __name__ == "__main__":
    main()

# Jira Integration - Usage Guide

## ✅ Status: Working and Tested

Your Jira integration is successfully connected to: `https://qpharma.atlassian.net`

---

## Current Test Results

Found **5 assigned tasks** in your account:

1. **[DSX-7314]** 5893 | Alexion HPP | NotifyMe Weekly Data for Direct Addition to Platform_01092026
   - Status: In Progress
   - Priority: High

2. **[DSX-7313]** 6137 | Ferring Ortho LDH | Notifyme data for Upload | 01092026
   - Status: In Progress
   - Priority: High

3. **[DSX-7303]** 6185F | Neurocrine TDHD- Notifyme data to upload on Platform along with the profiling file| 01082026
   - Status: In DEV QA
   - Priority: High

4. **[DSX-7302]** 6185T | Neurocrine TDHD- Notifyme data to upload on Platform along with the profiling file | 01082026
   - Status: In DEV QA
   - Priority: High

5. **[DSX-7297]** 6104 | Alexion NF1 - Notifyme Data for Upload | 01/07/2026
   - Status: In DEV QA
   - Priority: High

---

## Available Features

### 1. List Assigned Tasks ✓

```python
from jira_client import JiraClient

client = JiraClient()
response = client.search_issues('assignee = currentUser() AND resolution = Unresolved')
issues = response['issues']

for issue in issues:
    print(f"{issue['key']}: {issue['fields']['summary']}")
```

### 2. Get Task Description

```python
# Get specific issue details
issue = client.get_issue('DSX-7314')
print(f"Description: {issue['fields'].get('description', 'No description')}")
```

### 3. Change Task Status

```python
# Get available transitions
transitions = client.get_transitions('DSX-7314')
for t in transitions:
    print(f"- {t['name']} (ID: {t['id']})")

# Transition to new status
client.transition_issue('DSX-7314', 'Done')
```

### 4. Add Comment

```python
# Simple comment
client.add_comment('DSX-7314', 'Task completed successfully!')

# Comment with mentions
client.add_comment(
    'DSX-7314',
    'Please review this task',
    mention_emails=['colleague@qpharmacorp.com']
)
```

### 5. Assign Task

```python
# Find user
user_id = client.find_user_by_email('colleague@qpharmacorp.com')

# Assign issue
client.assign_issue('DSX-7314', user_id)
```

---

## Python Usage Examples

### Quick Script to List Your Tasks

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient

client = JiraClient()
response = client.search_issues('assignee = currentUser() AND resolution = Unresolved')

print(f"You have {len(response['issues'])} assigned tasks:\n")
for issue in response['issues']:
    print(f"- {issue['key']}: {issue['fields']['summary']}")
```

### Get Task Details

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient

client = JiraClient()
issue = client.get_issue('DSX-7314')

print(f"Key: {issue['key']}")
print(f"Summary: {issue['fields']['summary']}")
print(f"Status: {issue['fields']['status']['name']}")
print(f"Priority: {issue['fields']['priority']['name']}")
print(f"Assignee: {issue['fields']['assignee']['displayName']}")
print(f"\nDescription:\n{issue['fields'].get('description', 'No description')}")
```

### Update Task Status

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient

client = JiraClient()

# First, see what transitions are available
transitions = client.get_transitions('DSX-7314')
print("Available transitions:")
for t in transitions:
    print(f"  - {t['name']}")

# Then transition to desired status
client.transition_issue('DSX-7314', 'Done')
print("Status updated!")
```

### Add Comment

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient

client = JiraClient()

# Add a simple comment
client.add_comment('DSX-7314', 'Working on this task now.')
print("Comment added!")

# Add comment with mention
client.add_comment(
    'DSX-7314',
    'Task is ready for review',
    mention_emails=['manager@qpharmacorp.com']
)
print("Comment with mention added!")
```

---

## Command Line Usage

### Navigate to scripts directory:

```bash
cd ../.claude/skills/jira-integration/scripts
```

### Use the jira_client.py directly:

```bash
# List your tasks
python jira_client.py list

# Get issue details
python jira_client.py get DSX-7314

# Add comment
python jira_client.py comment DSX-7314 "Your comment here"

# Change status
python jira_client.py transition DSX-7314 "Done"
```

---

## Common JQL Queries

```python
# My open tasks
"assignee = currentUser() AND resolution = Unresolved"

# High priority tasks
"assignee = currentUser() AND priority = High"

# Tasks in specific status
"assignee = currentUser() AND status = 'In Progress'"

# Tasks updated recently
"assignee = currentUser() AND updated >= -7d"

# Tasks in specific project
"assignee = currentUser() AND project = DSX"

# Combine multiple conditions
"assignee = currentUser() AND status = 'In Progress' AND priority = High"
```

---

## Integration with Your Task Management API

You can now integrate Jira data with your Task Management API:

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient
import requests

# Get Jira tasks
jira = JiraClient()
jira_issues = jira.search_issues('assignee = currentUser()')['issues']

# Add to your API
for issue in jira_issues:
    task_data = {
        "title": f"{issue['key']}: {issue['fields']['summary']}",
        "description": issue['fields'].get('description', ''),
        "status": "in_progress" if issue['fields']['status']['name'] == "In Progress" else "pending",
        "priority": issue['fields'].get('priority', {}).get('name', 'medium').lower()
    }

    # Post to your API
    requests.post('http://localhost:8000/api/v1/tasks/', json=task_data)
```

---

## Files Location

- **Skill Directory:** `../.claude/skills/jira-integration/`
- **Client Script:** `../.claude/skills/jira-integration/scripts/jira_client.py`
- **Credentials:** `.env` (in parent directory)

---

## Environment Variables

Your `.env` file should have:

```bash
JIRA_URL=https://your-domain.atlassian.net/
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-api-token-here
```

See `.env.example` for the required environment variables.

---

## Next Steps

1. **Try the examples above** to interact with your Jira tasks
2. **Integrate with your Task Management API** to sync Jira tasks
3. **Automate workflows** by combining Jira operations

---

**Status: Ready to use! ✅**

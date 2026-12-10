---
description: Start outbound phone calls with a Famulor AI voice assistant, then read each call's status, AI summary and transcript.
layout:
  description:
    visible: false
---

# Famulor Calls
<!-- MANUAL: file_description -->
Blocks that start and read phone calls handled by [Famulor](https://www.famulor.io) AI voice assistants. Make Call dials a real number, so it is marked as an irreversible action; the other blocks only read.
<!-- END MANUAL -->

## Famulor Get Call

### What it is
Gets a Famulor call with its status, AI summary and transcript

### How it works
<!-- MANUAL: how_it_works -->
Calls `GET /api/v1/calls/{id}` and returns the call with its status, the AI summary written after the call, the call length and the transcript as `speaker: text` lines. While a call is still running, the summary and transcript are empty, so poll this block (or wait) until `status` is `completed`, `failed`, `no_answer` or `busy`.
<!-- END MANUAL -->

### Inputs

| Input | Description | Type | Required |
|-------|-------------|------|----------|
| call_id | ID of the call, e.g. from Make Call or List Calls. | str | Yes |

### Outputs

| Output | Description | Type |
|--------|-------------|------|
| error | Error message if the request failed | str |
| call | The call | FamulorCall |
| status | Call status, e.g. in_progress, completed, failed | str |
| summary | AI summary written after the call; empty until it ends | str |
| transcript | Transcript as 'speaker: text' lines; empty until available | str |
| duration_sec | Call length in seconds | int |

### Possible use case
<!-- MANUAL: use_case -->
After Make Call, an agent waits a few minutes, reads the call back, and writes the summary and the outcome into the customer's CRM record. If the status is `no_answer`, it schedules another attempt for the afternoon.
<!-- END MANUAL -->

---

## Famulor List Calls

### What it is
Lists Famulor calls, newest first, filtered by assistant, status, direction or time

### How it works
<!-- MANUAL: how_it_works -->
Calls `GET /api/v1/calls`, newest first, with the filters you set: assistant, status, direction (inbound, outbound or web), a created-at time window and free-text search. Empty filters are not sent. Each call is yielded on its own as well as in the `calls` list, and `total` is the number of matching calls across all pages.
<!-- END MANUAL -->

### Inputs

| Input | Description | Type | Required |
|-------|-------------|------|----------|
| assistant_id | Only calls handled by this assistant. Empty for all. | str | No |
| status | Only calls with this status. | "queued" \| "ringing" \| "in_progress" \| "completed" \| "failed" \| "no_answer" \| "busy" | No |
| direction | Only inbound, outbound or web calls. | "inbound" \| "outbound" \| "web" | No |
| created_from | Only calls created at or after this ISO 8601 time. | str | No |
| created_to | Only calls created at or before this ISO 8601 time. | str | No |
| query | Free-text search, e.g. a phone number. | str | No |
| limit | Maximum number of calls to return (1-200). | int | No |
| offset | Number of calls to skip, for paging. | int | No |

### Outputs

| Output | Description | Type |
|--------|-------------|------|
| error | Error message if the request failed | str |
| calls | Calls on this page | List[FamulorCall] |
| call | Each call, one at a time | FamulorCall |
| total | Total number of matching calls | int |

### Possible use case
<!-- MANUAL: use_case -->
Every evening an agent lists the day's completed inbound calls for the support assistant, reads the summaries, and posts a digest of open customer requests to the team.
<!-- END MANUAL -->

---

## Famulor Make Call

### What it is
Starts an outbound phone call in which a Famulor AI voice assistant talks to the person at the given number

### How it works
<!-- MANUAL: how_it_works -->
Calls `POST /api/v1/calls` with the assistant ID and the destination number in E.164 format, plus optional per-call variables (strings, numbers or booleans the assistant can use in the conversation) and an optional caller ID from your Famulor numbers. The number and IDs are checked before anything is sent, and the request is sent once with no automatic retry, so a call is never placed twice. If `wait_for_capacity` is on and all lines are busy, Famulor queues the call for up to 15 minutes and the block returns `queued: true` with the queued call's ID instead of a call ID. The call is placed and billed in the workspace behind your API key, so the block only accepts your own key.
<!-- END MANUAL -->

### Inputs

| Input | Description | Type | Required |
|-------|-------------|------|----------|
| assistant_id | ID of the assistant that makes the call. The assistant must be active. Get it from List Assistants. | str | Yes |
| to_number | Number to call, in E.164 format, e.g. +4930123456. | str | Yes |
| variables | Values the assistant can use in this call, e.g. {"customer_name": "Anna", "appointment": "Friday 10:00"}. Strings, numbers and booleans only. | Dict[str, Any] | No |
| phone_number_id | ID of one of your Famulor phone numbers to call from. Leave empty to use the assistant's default number. | str | No |
| wait_for_capacity | Queue the call for up to 15 minutes if all lines are busy, instead of failing. | bool | No |

### Outputs

| Output | Description | Type |
|--------|-------------|------|
| error | Error message if the call failed | str |
| call_id | ID of the new call; empty when the call was queued | str |
| status | Initial call status | str |
| queued | True when the call waits for free capacity | bool |
| scheduled_callback_id | ID of the queued call, when it was queued | str |

### Possible use case
<!-- MANUAL: use_case -->
When a lead fills in a form, an agent has a Famulor assistant call them within a minute, passing the lead's name and the product they asked about as variables. A Get Call block later reads the summary to decide whether to book a demo.
<!-- END MANUAL -->

---

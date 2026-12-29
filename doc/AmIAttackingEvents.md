

# AmIAttackingEvents Methods
| Method | Description |
| ------ | ----------- |
| [get_am_i_attacking_events](#get_am_i_attacking_events) | Get the Am I Attacking events detected for your organization |

## **get_am_i_attacking_events**
### Get the Am I Attacking events detected for your organization 
- Endpoint: `/am-i-attacking-events`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| since | Optional[str] | Only return events with an event_timestamp greater than or equal to this date (ISO 8601) | False | None |
| source_ip | Optional[str] | Filter events by source IP address | False | None |
| config_id | Optional[str] | Filter events by the configuration id that triggered them | False | None |
| scenario | Optional[str] | Filter events by attack scenario | False | None |
| behavior | Optional[str] | Filter events by attack behavior name | False | None |
| targeted_range | Optional[str] | Filter events by targeted /24 range | False | None |
| min_scenario_confidence | Optional[int] | Only return events with a scenario confidence greater than or equal to this value | False | None |
| page | int | Page number | False | 1 |
| size | int | Page size | False | 50 |
### Returns:
[AmIAttackingEventPage](./Models.md#amiattackingeventpage)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    AmIAttackingEvents,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttackingEvents(auth=auth)
try:
    response = client.get_am_i_attacking_events(
        since=None,
        source_ip=None,
        config_id=None,
        scenario=None,
        behavior=None,
        targeted_range=None,
        min_scenario_confidence=None,
        page=1,
        size=50,
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


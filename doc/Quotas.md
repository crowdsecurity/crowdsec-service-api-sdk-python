

# Quotas Methods
| Method | Description |
| ------ | ----------- |
| [get_quotas](#get_quotas) | Get the quotas of your organization and their current usage |

## **get_quotas**
### Get the quotas of your organization and their current usage 
- Endpoint: `/quotas`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
### Returns:
[QuotasReadResponse](./Models.md#quotasreadresponse)
### Usage

```python
from crowdsec_service_api import (
    Quotas,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Quotas(auth=auth)
try:
    response = client.get_quotas(
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


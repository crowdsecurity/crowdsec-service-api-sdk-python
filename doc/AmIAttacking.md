

# AmIAttacking Methods
| Method | Description |
| ------ | ----------- |
| [get_am_i_attacking_configs](#get_am_i_attacking_configs) | Get the Am I Attacking configurations of your organization |
| [create_am_i_attacking](#create_am_i_attacking) | Create an Am I Attacking configuration for your organization. This operation is submitted to quotas. |
| [get_am_i_attacking_summary](#get_am_i_attacking_summary) | Get the Am I Attacking summary of your organization |
| [get_am_i_attacking](#get_am_i_attacking) | Get an Am I Attacking configuration of your organization |
| [delete_am_i_attacking](#delete_am_i_attacking) | Delete an Am I Attacking configuration of your organization |
| [update_am_i_attacking](#update_am_i_attacking) | Update an Am I Attacking configuration of your organization |

## **get_am_i_attacking_configs**
### Get the Am I Attacking configurations of your organization 
- Endpoint: `/am-i-attacking`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
### Returns:
[list[AmIAttackingGetResponse]](./Models.md#list[amiattackinggetresponse])
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
try:
    response = client.get_am_i_attacking_configs(
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **create_am_i_attacking**
### Create an Am I Attacking configuration for your organization. This operation is submitted to quotas. 
- Endpoint: `/am-i-attacking`
- Method: `POST`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| request | [AmIAttackingCreateRequest](./Models.md#amiattackingcreaterequest) | Request body | Yes | - |
### Returns:
[AmIAttackingCreateResponse](./Models.md#amiattackingcreateresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
    AmIAttackingCreateRequest,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
request = AmIAttackingCreateRequest(
        name=My web servers,
        ips=['1.2.3.4', '2.2.2.2'],
        alarm_expiration=None,
)
try:
    response = client.create_am_i_attacking(
        request=request,
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **get_am_i_attacking_summary**
### Get the Am I Attacking summary of your organization 
- Endpoint: `/am-i-attacking/summary`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
### Returns:
[AmIAttackingGetSummaryResponse](./Models.md#amiattackinggetsummaryresponse)
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
try:
    response = client.get_am_i_attacking_summary(
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **get_am_i_attacking**
### Get an Am I Attacking configuration of your organization 
- Endpoint: `/am-i-attacking/{config_id}`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| config_id | str |  | True |  |
### Returns:
[AmIAttackingGetResponse](./Models.md#amiattackinggetresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
try:
    response = client.get_am_i_attacking(
        config_id='config_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **delete_am_i_attacking**
### Delete an Am I Attacking configuration of your organization 
- Endpoint: `/am-i-attacking/{config_id}`
- Method: `DELETE`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| config_id | str |  | True |  |
### Returns:
[AmIAttackingDeleteResponse](./Models.md#amiattackingdeleteresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
try:
    response = client.delete_am_i_attacking(
        config_id='config_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **update_am_i_attacking**
### Update an Am I Attacking configuration of your organization 
- Endpoint: `/am-i-attacking/{config_id}`
- Method: `PATCH`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| request | [AmIAttackingUpdateRequest](./Models.md#amiattackingupdaterequest) | Request body | Yes | - |
| config_id | str |  | True |  |
### Returns:
[AmIAttackingUpdateResponse](./Models.md#amiattackingupdateresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    AmIAttacking,
    ApiKeyAuth,
    AmIAttackingUpdateRequest,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = AmIAttacking(auth=auth)
request = AmIAttackingUpdateRequest(
        name=My web servers,
        ips=['1.2.3.4', '2.2.2.2'],
        alarm_expiration=None,
)
try:
    response = client.update_am_i_attacking(
        request=request,
        config_id='config_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


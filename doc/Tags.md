

# Tags Methods
| Method | Description |
| ------ | ----------- |
| [get_tags](#get_tags) | Get tags for your organization |
| [create_tag](#create_tag) | Create a tag for your organization |
| [get_tag](#get_tag) | Get a tag of your organization |
| [delete_tag](#delete_tag) | Delete a tag of your organization and unlink it from its entities |
| [update_tag](#update_tag) | Update a tag of your organization |
| [link_tag](#link_tag) | Link entities (engines, integrations) to a tag |
| [unlink_tag](#unlink_tag) | Unlink an entity from a tag |

## **get_tags**
### Get tags for your organization 
- Endpoint: `/tags`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| name_starts_with | Optional[str] | Filter tags by name starting with | False | None |
| page | int | Page number | False | 1 |
| size | int | Page size | False | 50 |
### Returns:
[TagResponsePage](./Models.md#tagresponsepage)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
try:
    response = client.get_tags(
        name_starts_with=None,
        page=1,
        size=50,
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **create_tag**
### Create a tag for your organization 
- Endpoint: `/tags`
- Method: `POST`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| request | [TagCreateRequest](./Models.md#tagcreaterequest) | Request body | Yes | - |
### Returns:
[TagResponse](./Models.md#tagresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 409 | Duplicate tag name |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
    TagCreateRequest,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
request = TagCreateRequest(
        name=None,
        description=None,
)
try:
    response = client.create_tag(
        request=request,
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **get_tag**
### Get a tag of your organization 
- Endpoint: `/tags/{tag_id}`
- Method: `GET`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| tag_id | str |  | True |  |
### Returns:
[TagResponse](./Models.md#tagresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
try:
    response = client.get_tag(
        tag_id='tag_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **delete_tag**
### Delete a tag of your organization and unlink it from its entities 
- Endpoint: `/tags/{tag_id}`
- Method: `DELETE`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| tag_id | str |  | True |  |
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
try:
    response = client.delete_tag(
        tag_id='tag_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **update_tag**
### Update a tag of your organization 
- Endpoint: `/tags/{tag_id}`
- Method: `PATCH`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| request | [TagPatchRequest](./Models.md#tagpatchrequest) | Request body | Yes | - |
| tag_id | str |  | True |  |
### Returns:
[TagResponse](./Models.md#tagresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
    TagPatchRequest,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
request = TagPatchRequest(
        description=None,
)
try:
    response = client.update_tag(
        request=request,
        tag_id='tag_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **link_tag**
### Link entities (engines, integrations) to a tag 
- Endpoint: `/tags/{tag_id}/entities`
- Method: `POST`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| request | [TagLinkEntityRequest](./Models.md#taglinkentityrequest) | Request body | Yes | - |
| tag_id | str |  | True |  |
### Returns:
[TagLinkEntityResponse](./Models.md#taglinkentityresponse)
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
    TagLinkEntityRequest,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
request = TagLinkEntityRequest(
        entities=None,
)
try:
    response = client.link_tag(
        request=request,
        tag_id='tag_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


## **unlink_tag**
### Unlink an entity from a tag 
- Endpoint: `/tags/{tag_id}/entities/{entity_id}`
- Method: `DELETE`

### Parameters:
| Parameter | Type | Description | Required | Default |
| --------- | ---- | ----------- | -------- | ------- |
| tag_id | str |  | True |  |
| entity_id | str |  | True |  |
### Errors:
| Code | Description |
| ---- | ----------- |
| 422 | Validation Error |
### Usage

```python
from crowdsec_service_api import (
    Tags,
    ApiKeyAuth,
)
from httpx import HTTPStatusError
auth = ApiKeyAuth(api_key='your_api_key')
client = Tags(auth=auth)
try:
    response = client.unlink_tag(
        tag_id='tag_id',
        entity_id='entity_id',
    )
    print(response)
except HTTPStatusError as e:
    print(f"An error occurred: {e.response.status_code} - {e.response.text}")
```


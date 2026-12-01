import json
from types import NoneType
from typing import Optional, Union, Annotated

from ..models import *
from ..base_model import Page, Service
from pydantic import BaseModel, Field
from pydantic.fields import FieldInfo
from httpx import Auth
from ..http_client import HttpClient

class Tags(Service):
    def __init__(self, auth: Auth, base_url: str = "https://admin.api.crowdsec.net/v1") -> None:
        super().__init__(base_url=base_url, auth=auth, user_agent="crowdsec_service_api/1.155.0")
    
    def get_tags(
        self,
        name_starts_with: Optional[str] = None,
        page: int = 1,
        size: int = 50,
    )-> TagResponsePage:
        endpoint_url = "/tags"
        loc = locals()
        headers = {}
        params = json.loads(
            TagsGetTagsQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = {}
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return TagResponsePage(_client=self, **response.json())
    
    def create_tag(
        self,
        request: TagCreateRequest,
    )-> TagResponse:
        endpoint_url = "/tags"
        loc = locals()
        headers = {}
        params = {}
        path_params = {}
        
        payload = json.loads(
            request.model_dump_json(
                exclude_none=True
            )
        ) if "request" in loc else None
        response = self.http_client.post(
            url=endpoint_url, path_params=path_params, params=params, headers=headers, json=payload
        )
        
        return TagResponse(**response.json())
    
    def get_tag(
        self,
        tag_id: str,
    )-> TagResponse:
        endpoint_url = "/tags/{tag_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            TagsGetTagPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return TagResponse(**response.json())
    
    def delete_tag(
        self,
        tag_id: str,
    ):
        endpoint_url = "/tags/{tag_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            TagsDeleteTagPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.delete(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return None
    
    def update_tag(
        self,
        request: TagPatchRequest,
        tag_id: str,
    )-> TagResponse:
        endpoint_url = "/tags/{tag_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            TagsUpdateTagPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.patch(
            url=endpoint_url, path_params=path_params, params=params, headers=headers, json=json.loads(
                request.model_dump_json(
                    exclude_unset=True
                )
            )
        )
        
        return TagResponse(**response.json())
    
    def link_tag(
        self,
        request: TagLinkEntityRequest,
        tag_id: str,
    )-> TagLinkEntityResponse:
        endpoint_url = "/tags/{tag_id}/entities"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            TagsLinkTagPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        payload = json.loads(
            request.model_dump_json(
                exclude_none=True
            )
        ) if "request" in loc else None
        response = self.http_client.post(
            url=endpoint_url, path_params=path_params, params=params, headers=headers, json=payload
        )
        
        return TagLinkEntityResponse(**response.json())
    
    def unlink_tag(
        self,
        tag_id: str,
        entity_id: str,
    ):
        endpoint_url = "/tags/{tag_id}/entities/{entity_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            TagsUnlinkTagPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.delete(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return None
    
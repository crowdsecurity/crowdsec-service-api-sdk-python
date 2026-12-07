import json
from types import NoneType
from typing import Optional, Union, Annotated

from ..models import *
from ..base_model import Page, Service
from pydantic import BaseModel, Field
from pydantic.fields import FieldInfo
from httpx import Auth
from ..http_client import HttpClient

class Integrations(Service):
    def __init__(self, auth: Auth, base_url: str = "https://admin.api.crowdsec.net/v1") -> None:
        super().__init__(base_url=base_url, auth=auth, user_agent="crowdsec_service_api/v0.23.2")
    
    def get_integrations(
        self,
        tag: Optional[list[str]] = None,
        page: int = 1,
        size: int = 50,
    )-> IntegrationGetResponsePage:
        endpoint_url = "/integrations"
        loc = locals()
        headers = {}
        params = json.loads(
            IntegrationsGetIntegrationsQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = {}
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return IntegrationGetResponsePage(_client=self, **response.json())
    
    def create_integration(
        self,
        request: IntegrationCreateRequest,
    )-> IntegrationCreateResponse:
        endpoint_url = "/integrations"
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
        
        return IntegrationCreateResponse(**response.json())
    
    def get_integration(
        self,
        integration_id: str,
    )-> IntegrationGetResponse:
        endpoint_url = "/integrations/{integration_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            IntegrationsGetIntegrationPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return IntegrationGetResponse(**response.json())
    
    def delete_integration(
        self,
        integration_id: str,
        force: bool = False,
    ):
        endpoint_url = "/integrations/{integration_id}"
        loc = locals()
        headers = {}
        params = json.loads(
            IntegrationsDeleteIntegrationQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = json.loads(
            IntegrationsDeleteIntegrationPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.delete(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return None
    
    def update_integration(
        self,
        request: IntegrationUpdateRequest,
        integration_id: str,
    )-> IntegrationUpdateResponse:
        endpoint_url = "/integrations/{integration_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            IntegrationsUpdateIntegrationPathParameters(**loc).model_dump_json(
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
        
        return IntegrationUpdateResponse(**response.json())
    
    def get_integration_content(
        self,
        integration_id: str,
        page: int = 1,
        page_size: Optional[int] = None,
        pull_limit: Optional[int] = None,
        enable_ip_aggregation: bool = False,
    )-> str:
        endpoint_url = "/integrations/{integration_id}/content"
        loc = locals()
        headers = {}
        params = json.loads(
            IntegrationsGetIntegrationContentQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = json.loads(
            IntegrationsGetIntegrationContentPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return response.text
    
    def get_integration_content_stream(
        self,
        integration_id: str,
        startup: bool = False,
    ):
        endpoint_url = "/integrations/{integration_id}/v1/decisions/stream"
        loc = locals()
        headers = {}
        params = json.loads(
            IntegrationsGetIntegrationContentStreamQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = json.loads(
            IntegrationsGetIntegrationContentStreamPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return None
    
    def associate_tags_with_integration(
        self,
        request: IntegrationAssociateTagsRequest,
        integration_id: str,
    )-> IntegrationAssociateTagsResponse:
        endpoint_url = "/integrations/{integration_id}/tags"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            IntegrationsAssociateTagsWithIntegrationPathParameters(**loc).model_dump_json(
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
        
        return IntegrationAssociateTagsResponse(**response.json())
    
    def disassociate_tags_with_integration(
        self,
        integration_id: str,
        tag_name: str,
    ):
        endpoint_url = "/integrations/{integration_id}/tags/{tag_name}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            IntegrationsDisassociateTagsWithIntegrationPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.delete(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return None
    
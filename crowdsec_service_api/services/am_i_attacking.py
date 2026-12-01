import json
from types import NoneType
from typing import Optional, Union, Annotated

from ..models import *
from ..base_model import Page, Service
from pydantic import BaseModel, Field
from pydantic.fields import FieldInfo
from httpx import Auth
from ..http_client import HttpClient

class AmIAttacking(Service):
    def __init__(self, auth: Auth, base_url: str = "https://admin.api.crowdsec.net/v1") -> None:
        super().__init__(base_url=base_url, auth=auth, user_agent="crowdsec_service_api/1.155.0")
    
    def get_am_i_attacking_configs(
        self,
    )-> list[AmIAttackingGetResponse]:
        endpoint_url = "/am-i-attacking"
        loc = locals()
        headers = {}
        params = {}
        path_params = {}
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return [AmIAttackingGetResponse(**item) for item in response.json()]
    
    def create_am_i_attacking(
        self,
        request: AmIAttackingCreateRequest,
    )-> AmIAttackingCreateResponse:
        endpoint_url = "/am-i-attacking"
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
        
        return AmIAttackingCreateResponse(**response.json())
    
    def get_am_i_attacking_summary(
        self,
    )-> AmIAttackingGetSummaryResponse:
        endpoint_url = "/am-i-attacking/summary"
        loc = locals()
        headers = {}
        params = {}
        path_params = {}
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return AmIAttackingGetSummaryResponse(**response.json())
    
    def get_am_i_attacking(
        self,
        config_id: str,
    )-> AmIAttackingGetResponse:
        endpoint_url = "/am-i-attacking/{config_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            AmIAttackingGetAmIAttackingPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return AmIAttackingGetResponse(**response.json())
    
    def delete_am_i_attacking(
        self,
        config_id: str,
    )-> AmIAttackingDeleteResponse:
        endpoint_url = "/am-i-attacking/{config_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            AmIAttackingDeleteAmIAttackingPathParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        
        response = self.http_client.delete(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return AmIAttackingDeleteResponse(**response.json())
    
    def update_am_i_attacking(
        self,
        request: AmIAttackingUpdateRequest,
        config_id: str,
    )-> AmIAttackingUpdateResponse:
        endpoint_url = "/am-i-attacking/{config_id}"
        loc = locals()
        headers = {}
        params = {}
        path_params = json.loads(
            AmIAttackingUpdateAmIAttackingPathParameters(**loc).model_dump_json(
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
        
        return AmIAttackingUpdateResponse(**response.json())
    
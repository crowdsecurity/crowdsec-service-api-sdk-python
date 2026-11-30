import json
from types import NoneType
from typing import Optional, Union, Annotated

from ..models import *
from ..base_model import Page, Service
from pydantic import BaseModel, Field
from pydantic.fields import FieldInfo
from httpx import Auth
from ..http_client import HttpClient

class AmIAttackingEvents(Service):
    def __init__(self, auth: Auth, base_url: str = "https://admin.api.crowdsec.net/v1") -> None:
        super().__init__(base_url=base_url, auth=auth, user_agent="crowdsec_service_api/v0.23.1")
    
    def get_am_i_attacking_events(
        self,
        since: Optional[str] = None,
        source_ip: Optional[str] = None,
        config_id: Optional[str] = None,
        scenario: Optional[str] = None,
        behavior: Optional[str] = None,
        targeted_range: Optional[str] = None,
        min_scenario_confidence: Optional[int] = None,
        page: int = 1,
        size: int = 50,
    )-> AmIAttackingEventPage:
        endpoint_url = "/am-i-attacking-events"
        loc = locals()
        headers = {}
        params = json.loads(
            AmIAttackingEventsGetAmIAttackingEventsQueryParameters(**loc).model_dump_json(
                exclude_none=True
            )
        )
        path_params = {}
        
        response = self.http_client.get(
            url=endpoint_url, path_params=path_params, params=params, headers=headers
        )
        
        return AmIAttackingEventPage(_client=self, **response.json())
    
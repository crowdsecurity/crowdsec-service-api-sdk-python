# Introduction

**crowdsec_service_api** is a Python library to use the [Crowdsec Service API](https://docs.crowdsec.net/u/service_api/intro/).
You can manage your Crowdsec resources such as (blocklists, integrations) from your Python applications.

If you have any question, any remark, or if you find a bug in this library, please [open an issue](https://github.com/crowdsecurity/crowdsec-service-api-sdk-python/issues).

You can find a Quickstart about this SDK, following this [documentation](https://docs.crowdsec.net/u/service_api/sdks)



## API Endpoint services

[Allowlists](./Allowlists.md)

[Blocklists](./Blocklists.md)

[Integrations](./Integrations.md)

[Decisions](./Decisions.md)

[Engines](./Engines.md)

[Info](./Info.md)

[Metrics](./Metrics.md)

[Tags](./Tags.md)

[Quotas](./Quotas.md)

[AmIAttacking](./AmIAttacking.md)

[AmIAttackingEvents](./AmIAttackingEvents.md)

[Hub](./Hub.md)

[Cves](./Cves.md)

[Vendors](./Vendors.md)

[Products](./Products.md)

[TrackerTags](./TrackerTags.md)

[Fingerprints](./Fingerprints.md)

[TrackerEvents](./TrackerEvents.md)

## API Endpoint models

[AggregatedDecisionItem](./Models.md#aggregateddecisionitem)

[AggregatedDecisionsGetResponse](./Models.md#aggregateddecisionsgetresponse)

[AggregatedDecisionsGetResponsePage](./Models.md#aggregateddecisionsgetresponsepage)

[AggregatedDecisionsSortBy](./Models.md#aggregateddecisionssortby)

[AlarmExpiration](./Models.md#alarmexpiration)

[AllowlistCreateRequest](./Models.md#allowlistcreaterequest)

[AllowlistCreateResponse](./Models.md#allowlistcreateresponse)

[AllowlistGetItemsResponse](./Models.md#allowlistgetitemsresponse)

[AllowlistGetItemsResponsePage](./Models.md#allowlistgetitemsresponsepage)

[AllowlistGetResponse](./Models.md#allowlistgetresponse)

[AllowlistGetResponsePage](./Models.md#allowlistgetresponsepage)

[AllowlistItemUpdateRequest](./Models.md#allowlistitemupdaterequest)

[AllowlistItemUpdateResponse](./Models.md#allowlistitemupdateresponse)

[AllowlistItemsCreateRequest](./Models.md#allowlistitemscreaterequest)

[AllowlistScope](./Models.md#allowlistscope)

[AllowlistSubscriberEntity](./Models.md#allowlistsubscriberentity)

[AllowlistSubscriberEntityPage](./Models.md#allowlistsubscriberentitypage)

[AllowlistSubscribersCount](./Models.md#allowlistsubscriberscount)

[AllowlistSubscription](./Models.md#allowlistsubscription)

[AllowlistSubscriptionRequest](./Models.md#allowlistsubscriptionrequest)

[AllowlistSubscriptionResponse](./Models.md#allowlistsubscriptionresponse)

[AllowlistUpdateRequest](./Models.md#allowlistupdaterequest)

[AllowlistUpdateResponse](./Models.md#allowlistupdateresponse)

[AmIAttackingCreateRequest](./Models.md#amiattackingcreaterequest)

[AmIAttackingCreateResponse](./Models.md#amiattackingcreateresponse)

[AmIAttackingDeleteResponse](./Models.md#amiattackingdeleteresponse)

[AmIAttackingEventPage](./Models.md#amiattackingeventpage)

[AmIAttackingEventResponse](./Models.md#amiattackingeventresponse)

[AmIAttackingGetResponse](./Models.md#amiattackinggetresponse)

[AmIAttackingGetSummaryResponse](./Models.md#amiattackinggetsummaryresponse)

[AmIAttackingUpdateRequest](./Models.md#amiattackingupdaterequest)

[AmIAttackingUpdateResponse](./Models.md#amiattackingupdateresponse)

[ApiKeyCredentials](./Models.md#apikeycredentials)

[AttackBehaviorResponse](./Models.md#attackbehaviorresponse)

[AttackDetailsResponse](./Models.md#attackdetailsresponse)

[AttacksMetrics](./Models.md#attacksmetrics)

[BasicAuthCredentials](./Models.md#basicauthcredentials)

[BlocklistAddIPsRequest](./Models.md#blocklistaddipsrequest)

[BlocklistCategory](./Models.md#blocklistcategory)

[BlocklistContentStats](./Models.md#blocklistcontentstats)

[BlocklistCreateRequest](./Models.md#blocklistcreaterequest)

[BlocklistDeleteIPsRequest](./Models.md#blocklistdeleteipsrequest)

[BlocklistIncludeFilters](./Models.md#blocklistincludefilters)

[BlocklistOrigin](./Models.md#blocklistorigin)

[BlocklistSearchRequest](./Models.md#blocklistsearchrequest)

[BlocklistShareRequest](./Models.md#blocklistsharerequest)

[BlocklistSources](./Models.md#blocklistsources)

[BlocklistStats](./Models.md#blockliststats)

[BlocklistSubscriberEntity](./Models.md#blocklistsubscriberentity)

[BlocklistSubscriberEntityPage](./Models.md#blocklistsubscriberentitypage)

[BlocklistSubscribersCount](./Models.md#blocklistsubscriberscount)

[BlocklistSubscriptionRequest](./Models.md#blocklistsubscriptionrequest)

[BlocklistSubscriptionResponse](./Models.md#blocklistsubscriptionresponse)

[BlocklistUpdateRequest](./Models.md#blocklistupdaterequest)

[BlocklistUsageStats](./Models.md#blocklistusagestats)

[Body_uploadBlocklistContent](./Models.md#body_uploadblocklistcontent)

[CVESubscription](./Models.md#cvesubscription)

[ComputedMetrics](./Models.md#computedmetrics)

[ComputedSavedMetrics](./Models.md#computedsavedmetrics)

[CtiAs](./Models.md#ctias)

[CtiBehavior](./Models.md#ctibehavior)

[CtiCategory](./Models.md#cticategory)

[CtiCountry](./Models.md#cticountry)

[CtiIp](./Models.md#ctiip)

[CtiQuotaRead](./Models.md#ctiquotaread)

[CtiQuotaType](./Models.md#ctiquotatype)

[CtiScenario](./Models.md#ctiscenario)

[DecisionCreateRequest](./Models.md#decisioncreaterequest)

[DecisionCreateResponse](./Models.md#decisioncreateresponse)

[DecisionMachineState](./Models.md#decisionmachinestate)

[DecisionMachineStateEnum](./Models.md#decisionmachinestateenum)

[DecisionResponse](./Models.md#decisionresponse)

[DecisionTargetModel](./Models.md#decisiontargetmodel)

[DecisionTargetType](./Models.md#decisiontargettype)

[DecisionsGetResponsePage](./Models.md#decisionsgetresponsepage)

[DecisionsSortBy](./Models.md#decisionssortby)

[DecisionsSortOrder](./Models.md#decisionssortorder)

[EngineAssociateTagsRequest](./Models.md#engineassociatetagsrequest)

[EngineAssociateTagsResponse](./Models.md#engineassociatetagsresponse)

[EngineGetResponse](./Models.md#enginegetresponse)

[EngineGetResponsePage](./Models.md#enginegetresponsepage)

[EntityType](./Models.md#entitytype)

[FingerprintSubscription](./Models.md#fingerprintsubscription)

[GetRemediationMetricsResponse](./Models.md#getremediationmetricsresponse)

[HTTPValidationError](./Models.md#httpvalidationerror)

[HubItem](./Models.md#hubitem)

[HubItems](./Models.md#hubitems)

[InfoResponse](./Models.md#inforesponse)

[IntegrationAssociateTagsRequest](./Models.md#integrationassociatetagsrequest)

[IntegrationAssociateTagsResponse](./Models.md#integrationassociatetagsresponse)

[IntegrationCreateRequest](./Models.md#integrationcreaterequest)

[IntegrationCreateResponse](./Models.md#integrationcreateresponse)

[IntegrationGetResponse](./Models.md#integrationgetresponse)

[IntegrationGetResponsePage](./Models.md#integrationgetresponsepage)

[IntegrationType](./Models.md#integrationtype)

[IntegrationUpdateRequest](./Models.md#integrationupdaterequest)

[IntegrationUpdateResponse](./Models.md#integrationupdateresponse)

[Links](./Models.md#links)

[LogProcessorGetResponse](./Models.md#logprocessorgetresponse)

[LogProcessorsGetResponsePage](./Models.md#logprocessorsgetresponsepage)

[MetricUnits](./Models.md#metricunits)

[OperatingSystem](./Models.md#operatingsystem)

[Operation](./Models.md#operation)

[OriginMetrics](./Models.md#originmetrics)

[OutputFormat](./Models.md#outputformat)

[Permission](./Models.md#permission)

[PricingTiers](./Models.md#pricingtiers)

[PublicBlocklistResponse](./Models.md#publicblocklistresponse)

[PublicBlocklistResponsePage](./Models.md#publicblocklistresponsepage)

[QuotaReadResponse](./Models.md#quotareadresponse)

[QuotasReadResponse](./Models.md#quotasreadresponse)

[RawMetrics](./Models.md#rawmetrics)

[RemediationComponentGetResponse](./Models.md#remediationcomponentgetresponse)

[RemediationComponentsGetResponsePage](./Models.md#remediationcomponentsgetresponsepage)

[RemediationMetrics](./Models.md#remediationmetrics)

[RemediationMetricsData](./Models.md#remediationmetricsdata)

[RemediationStats](./Models.md#remediationstats)

[Share](./Models.md#share)

[SourceInfo](./Models.md#sourceinfo)

[SourceType](./Models.md#sourcetype)

[Stats](./Models.md#stats)

[SubscriberEntityType](./Models.md#subscriberentitytype)

[TagCreateRequest](./Models.md#tagcreaterequest)

[TagLinkEntityRequest](./Models.md#taglinkentityrequest)

[TagLinkEntityResponse](./Models.md#taglinkentityresponse)

[TagPatchRequest](./Models.md#tagpatchrequest)

[TagResponse](./Models.md#tagresponse)

[TagResponsePage](./Models.md#tagresponsepage)

[ValidationError](./Models.md#validationerror)

[VendorSubscription](./Models.md#vendorsubscription)

[capi__entities__lists_subscriber_entity__BlocklistSubscription](./Models.md#capi__entities__lists_subscriber_entity__blocklistsubscription)

[src__api__v1__models__integrations__BlocklistSubscription](./Models.md#src__api__v1__models__integrations__blocklistsubscription)

[AppsecConfigIndex](./Models.md#appsecconfigindex)

[AppsecRuleIndex](./Models.md#appsecruleindex)

[CollectionIndex](./Models.md#collectionindex)

[ContextIndex](./Models.md#contextindex)

[Index](./Models.md#index)

[ParserIndex](./Models.md#parserindex)

[PostoverflowIndex](./Models.md#postoverflowindex)

[ScenarioIndex](./Models.md#scenarioindex)

[VersionDetail](./Models.md#versiondetail)

[AdjustmentScore](./Models.md#adjustmentscore)

[AffectedComponent](./Models.md#affectedcomponent)

[AttackDetail](./Models.md#attackdetail)

[AttackerObjective](./Models.md#attackerobjective)

[Behavior](./Models.md#behavior)

[BlocklistSubscription](./Models.md#blocklistsubscription)

[CVEEventOutput](./Models.md#cveeventoutput)

[CVEExploitationPhase](./Models.md#cveexploitationphase)

[CVEResponseDetailed](./Models.md#cveresponsedetailed)

[CVEsubscription](./Models.md#cvesubscription)

[CWE](./Models.md#cwe)

[Classification](./Models.md#classification)

[Classifications](./Models.md#classifications)

[ExploitationPhase](./Models.md#exploitationphase)

[ExploitationPhaseChangeEventItem](./Models.md#exploitationphasechangeeventitem)

[ExploitationPhaseChangeEventsResponsePage](./Models.md#exploitationphasechangeeventsresponsepage)

[FacetBucket](./Models.md#facetbucket)

[FingerprintEventOutput](./Models.md#fingerprinteventoutput)

[FingerprintRuleResponse](./Models.md#fingerprintruleresponse)

[FingerprintTimelineItem](./Models.md#fingerprinttimelineitem)

[GetCVEIPsResponsePage](./Models.md#getcveipsresponsepage)

[GetCVEProtectRulesResponse](./Models.md#getcveprotectrulesresponse)

[GetCVEResponse](./Models.md#getcveresponse)

[GetCVESubscribedIntegrationsResponsePage](./Models.md#getcvesubscribedintegrationsresponsepage)

[GetCVEsResponsePage](./Models.md#getcvesresponsepage)

[GetCVEsSortBy](./Models.md#getcvessortby)

[GetCVEsSortOrder](./Models.md#getcvessortorder)

[GetFingerprintIPsResponsePage](./Models.md#getfingerprintipsresponsepage)

[GetFingerprintRulesResponsePage](./Models.md#getfingerprintrulesresponsepage)

[GetFingerprintSubscribedIntegrationsResponsePage](./Models.md#getfingerprintsubscribedintegrationsresponsepage)

[GetVendorIPsResponsePage](./Models.md#getvendoripsresponsepage)

[GetVendorSubscribedIntegrationsResponsePage](./Models.md#getvendorsubscribedintegrationsresponsepage)

[History](./Models.md#history)

[IPItem](./Models.md#ipitem)

[IndicatorHttpPath](./Models.md#indicatorhttppath)

[IndicatorType](./Models.md#indicatortype)

[IndicatorsSortBy](./Models.md#indicatorssortby)

[IndustryRiskProfile](./Models.md#industryriskprofile)

[IndustryType](./Models.md#industrytype)

[IntegrationResponse](./Models.md#integrationresponse)

[IntervalOptions](./Models.md#intervaloptions)

[IpsDetailsStats](./Models.md#ipsdetailsstats)

[Location](./Models.md#location)

[LookupImpactCVEItem](./Models.md#lookupimpactcveitem)

[LookupImpactFingerprintItem](./Models.md#lookupimpactfingerprintitem)

[LookupImpactResponsePage](./Models.md#lookupimpactresponsepage)

[LookupListItemWithStats](./Models.md#lookuplistitemwithstats)

[LookupListWithStatsResponsePage](./Models.md#lookuplistwithstatsresponsepage)

[MitreTechnique](./Models.md#mitretechnique)

[ProtectRule](./Models.md#protectrule)

[ProtectRuleTag](./Models.md#protectruletag)

[Reference](./Models.md#reference)

[ScoreBreakdown](./Models.md#scorebreakdown)

[Scores](./Models.md#scores)

[SinceOptions](./Models.md#sinceoptions)

[SubscribeCVEIntegrationRequest](./Models.md#subscribecveintegrationrequest)

[SubscribeFingerprintIntegrationRequest](./Models.md#subscribefingerprintintegrationrequest)

[SubscribeVendorIntegrationRequest](./Models.md#subscribevendorintegrationrequest)

[ThreatContext](./Models.md#threatcontext)

[TimelineItem](./Models.md#timelineitem)

[TopProductItem](./Models.md#topproductitem)

[VendorSortBy](./Models.md#vendorsortby)

[VendorStatsResponse](./Models.md#vendorstatsresponse)
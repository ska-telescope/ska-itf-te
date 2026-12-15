# Version History

## Unreleased
* [AT-3977]
  * change pipeline runners back to stfc as itf is down

## 32.5.0
* [AT-850]
  * Add attributes from meerkat wms tango devices to central controller archive config
* [AT-3885]
  * Upgrade ska-csp-lmc-mid to `1.11.0`
  * Upgrade ska-sdp to `2.10.0`
  * Upgrade vis-receive to `10.1.1`
  * Upgrade ska-tmc-mid to `1.27.2`
  * Use ska-sdp-assignres and ska-sdp-configure v2.2
  * Update assignresources.json keys to match new schema, keep some legacy keys required by ska-tmc-assignresources v2.4
  * Include gpm files for staging dishes based off site's ska001 gpm file
    * This includes updating the Makefile to point to ITF folder, while keeping ska-mid `values.yml` pointing to site's folder
* [AT-3871]
  * Fixes for band 5 teapot testing in python tests so no variables are needed when running the job
  * Temporary dev images for IERS bypass and dishleafnode removed but commented for reference
  * Update b5 layout file to use schema 1.3
  * Update teapot gpm files to match that done in [AIV-835]
  * Upgrade ska-tmc-mid to `1.25.2`
* [AT-3931]
  * upgrade ska-tango-taranta chart to `2.18.11`

## 32.4.1
* [AT-3896]
  * upgrade ska-mid-meerkat-wms-tango-device chart to `0.3.1`
* [AT-3902]
  * Upgrade SKA-AMS:
    * ska-tango-tangogql-ariadne to `1.1.2`
    * ska-icams-web-app to `1.7.0`
    * ska-web-s2i-flask-tango-panicapi to `1.4.4`
* [AT-3915]
  * create EDA config files for ska045, ska048 and ska101 using ska001 as a starting point.   Excluded spfrxpu and spfc attributes (to be added back later)

## 32.4.0
* [AT-3860]
  * Bring back ska-mid-cbf-tdc-mcs upgrade to `1.4.2`
  * Bring back ska-mid-cbf-engineering-console upgrade to `2.0.1`
* [KAR-2516]
  * Added new DS and DishManager attributes for the EDA
    * lastcommandfailure for dishmanager and ds_manager
    * lasttangoeventerror for dishmanager
  * Added 4 new spectrum attributes for dishmanager (lrcexecuting, lrcfinished, lrcqueue,    _lrcevent)
* [AT-3883]
  * Upgrade ska-oso-integration to `2.9.0`
  * Include dev image for `cspsubarrayleafnode` to fix IERS issue

## 32.3.2
* [AT-3878]
  * Upgrade dish-lmc to `11.0.1`
* [AT-3880]
  * Add ska-mid-meerkat-wms-tango-device chart
* [AT-3837]
  * Add IC@MS chart and deployment jobs for Mid ITF.
* [AT-3824]
  * Add EDA config for SKA081

## 32.3.1
* [AT-3886]
  * Updated Makefile submodule
  * Fixed utility script
  * Upgrade SFPRx Console to `4.0.1`

## 32.3.0
* [AT-3888]
  * Rollback ska-mid-cbf-tdc-mcs to `1.4.1`
  * Rollback ska-mid-cbf-engineering-console to `2.0.0`
  * Upgrade octopus backend to `0.14.6` 
  * Upgrade octopus frontend to `0.14.18` 
* [AIV-837]
  * Updated dish positions for SKA001, SKA036, SKA077, SKA100

## 32.2.1
* [AT-3811]
  * Added azimuth_status_v_setmax and azimuth_status_v_shape to EDA dish configs
* [AT-3870]
  * Upgrade vis-receive to `10.0.1`
  * Set the cspsubarrayleafnode DelayModelTimeInAdvance to 15 (was 30) seconds in the value file
* [AT-3861]
  * Upgrade octopus backend to `0.9.6` 
  * Upgrade octopus frontend to `0.9.5`

## 32.2.0
* [AT-3860]
  * Upgrade ska-mid-cbf-tdc-mcs to `1.4.2`
  * Upgrade ska-mid-cbf-engineering-console to `2.0.1`
* [AIV-835]
  * Update Mid-AA B2 GPM files for SKA001, SKA036, SKA077, SKA100 
* [AT-3859]
  * Upgrade ska-dataproduct-dashboard to `0.19.0`
  * Upgrade ska-oso-integration to `2.7.0`
  * Upgrade ska-db-oda-umbrella to `19.6.0`, was dependent on postgres v18 and BANG-1762

## 32.1.0
* [AT-3862]
  * Revert ska-tango-base and ska-tango-util back to `1.1.0` due to SKB-1601

## 32.0.0
* [AT-3826]
  * Update to vis-receive 10.0.0 with necessary changes to our assign resources and configure jsons
  * Undid temporary mapping swap of VCC 1 and VCC 2 to SKA036 and SKA001 repectively in staging environment.
  * Set DishVccUri back to "car:ska-mid?27.3.0#tmdata"
  * Include a make target to override labeled tags and releases to conform to PEP 440 standards that clash with Docker / OCI standards, before running `set-release` and similar make targets
* [AT-3650]
  * Create deployment and test jobs for the central controller to the teapot (default dish is SKA102)
  * Add tmc dish values files for the three Teapot dish setup combinations
  * Add global pointing model data for bands 1, 2 and 5 for Teapot SKA101 and SKA102
  * Add layout file for ITF B5DC setup testing
  * Add VCC configs for the three Teapot dish setup combinations
* [AIV-824]
  * Added Mid AA pointing models for SKA001, SKA036, SKA077, SKA100
* [AT-3815]
  * Upgrade ska-tango-base to `1.2.1`
  * Upgrade ska-tango-utils to `1.2.1`
* [AT-3812]
  * Upgrade ska-tmc-mid to `1.25.1`
* [AT-3758]
  * Upgradability test for ska-mid chart (manual trigger only)

## 31.5.2
* [AT-3783]
  * Upgrade ska-tmc-mid to `1.25.0`
  * Upgrade ska-oso-integration to `2.5.1`
  * upgrade ska-db-oda-umbrella to `19.2.2`
  * Upgrade ska-mid-itf-engineering-tools to `0.12.0`
* [AT-3807]
  * Added EDA config for SKA046 to Telmodel
* [AT-3733]
  * Ansible playbook tested for use on site, including validation of new IP, serial number is recorded.

## 31.5.1
* [AT-3797]
  * Clean up the pipelines after the uv migration by removing the python uv publish jobs
  * Put `testing` namespace test jobs in tagged pipelines
  * Update smoke test that checks telescope state to be fine with dishes starting up in either STOW or STANDBY_LP
  * Cherry-picked in a casacore fix for mac users from [AT-3758]
* [AT-3798]
  * Upgrade ska-csp-lmc-mid to `1.8.0`
  * Upgrade ska-sdp to `2.6.2`
  * Upgrade ska-dish-lmc to `10.0.2`
  * Upgrade ska-tango-archiver to `5.0.4`
  * Upgrade ska-mid-itf-engineering-tools to `0.11.4`

## 31.5.0
* [AT-3786] 
  * Update EDA dish configs so that all spfc attributes are on the same ES
  * reinstate staging dish eda configs
* [AT-3730]
  * Get logs for DishLMC namespaces in pipelines
* [AT-3774]
  * Upgrade TMC to `1.21.3`
* [AT-3762]
  * Added ska102 dish archive config file for staging to test using the teapot server EDA
* [AT-3763]
  * Temporary mapping swap of VCC 1 and VCC 2 to SKA036 and SKA001 repectively in staging environment. Note setting of DishVccUri: "car:ska-mid?31.4.1-vcc-swap#tmdata"
* [AT-3767]
  * Upgraded sdp to `2.6.1`
  * Upgraded vis-receive to `9.1.0`
* [AT-3732]
  * Force-deleting zombie pods
* [AT-3765]
  * Restored sleep for `cbfSimulationMode` event not emitted; kept waits for `cbf.controller` state instead of sleep(n)s.
* [AT-3761]
  * Updated test code to wait for actual control system events instead of sleep(n)ing.
* [AT-3731]
  * Completed `uv` migration in this and `.engineering-tools` repository, and sped up `uv sync` jobs by grouping dependencies for installation.
  * Patched SDP Config scripts job TTL to avoid CI pipeline race condition.

## 31.4.0
* [SKB-1436]
  * Upgraded TMC to `1.21.2`
  * Removed vis-receive sleep in e2e test
* [AT-3756]
  * Upgrade dish-lmc to `10.0.1`
  * Upgrade TMC to `1.21.2`

## 31.2.2
* [AT-3734]
  * Upgrade dish-lmc to `10.0.0`
  * Upgrade TMC to `1.21.1`
* [AT-3712]
  * Ansible playbook to set up NTP server on SPFRx, implemented adding hosts according to DISH_INDEX

## 31.2.1
* [AT-3726]
  * Upgrade ska-mid-dish-spfrx-talondx-console to `3.1.2`
* [AT-3713]
  * Ansible playbook updates for SPFRx in Makefile
* [AT-3640]
  * Added ska-eda-rest-api as a dependency of ska-mid. The EDA API charts and core values have been migrated to the ska-eda-api repository.
* [AT-3714]
  * Upgrade ska-oso-integration to `2.3.0`
  * Upgrade ska-db-oda-umbrella to `18.1.0`
* [AT-3708] & [SKB-1387]
  * Upgrade to ska-tmc-mid `1.21.0` for 5-point scan testing and holography
  * Upgrade ska-tmc-configure schema interface to v6.1

## 31.2.0
* [AT-3698]
  * Ansible playbook updates for SPFRx network configuration changes (ITF and provisionally site)
* [AT-3715]
  * Upgrade dish-lmc to `9.5.0`
* [SKB-1368]
  * Fix telescope name in layout files

## 31.1.0
* [AT-3424]
  * Extended Helm chart caching to deployment jobs to speed up deploy stage execution
* [AT-3711]
  * Upgrade tangoGQL-ariadne to `1.0.13`
* [AT-3704]
  * Upgrade dish-lmc to `9.4.0`
  * Upgrade csp-lmc to `1.7.0`
  * merge in skb-956 which introduces changes to the layout files and an update to the schema to 1.3
  * Upgrade octopus frontend to `0.6.6`
* [SKB-956]
  * Update layout files to schema version 1.3

## 31.0.0
* [AT-3683]
  * Upgrade octopus backend to `0.6.3` 
  * Upgrade octopus frontend to `0.6.3`
* [AT-3673]
  * Upgrade ska-mid-dish-spfrx-talondx-console to `3.0.0`
  * Upgrade taranta to `2.18.7`
* [AT-3619]
  * Add option to run TMC tests using TMC command payloads generated using OSO scripting.

## 30.5.0
* [AT-3675]
  * Update SKA077 coordinates in the mid-layout file
* [SKB-1006]
  * Upgrade ska-tango-archiver to `5.0.4-rc.1`
  * Set archiver default logging level to INFO and add console logging target
* [AT-3665]
  * Upgrade ska-tangogql-ariadne to `1.0.11`
  * Upgrade vis-receive to `8.1.1`
  * Upgrade ska-mid-wms to `1.1.1`
* [AT-3668]
  * Added the following attributes to the dish archiver configs (example for ska001):
  * ska001/spf/spfc/b1defaultstartstate
  * ska001/spf/spfc/b2defaultstartstate
  * ska001/spf/spfc/b345defaultstartstate
  * ska001/spf/spfc/operatingmode
  * mid-dish/dish-manager/ska001/status
  * mid-dish/dish-manager/ska001/dscerrorstatuses
* [AT-3656]
  * Upgrade ska-mid-cbf-tdc-mcs to `1.4.1`
  * Upgrade ska-mid-cbf-engineering-console `2.0.0` which includes using BAR for artefact downloads
* [AT-3651]
  * Add kubernetes python package to resolve ITF smoke tests failure following AT-2200.
* [AT-3669]
  * Add make target for executing multiple scan test (no reconfigure) in KAPB
* [AT-3659]
  * Upgrade octopus backend to `0.4.6`
  * Upgrade octopus frontend to `0.4.27`
  * Add `deployEnv` variable to octopus values
* [AT-3655]
  * Updated [vcc-config](tmdata/instrument/ska1_mid_aa/vcc-config/ska-mid-cbf-system-parameters.json) file for Mid-AA (Mid CBF SysParams)
  * Allow configuration of dish VCC config source and filepath in tests using DISH_VCC_CONFIG_SOURCE and DISH_VCC_CONFIG_FILE_PATH env vars respectively.
* [AT-3658]
  * Added microwave_mixer_voltage to archiver config files.

## 30.3.1
* [AT-3645]
  * Product upgrades:
    * ska-tango-base and ska-tango-util to `1.1.0`
    * ska-csp-lmc-mid to `1.6.0`
    * oso-integration to `2.1.0`
    * ska-db-oda-umbrella to `17.4.0`
    * ska-mid-dish-spfrx-talondx-console to `2.1.1`
  * Updated the ska-sdp-configure schema interface to `1.0`
* [AT-3646]
  * Upgrade dpd to `0.17.0`
* [AT-3621]
  * Migrated the confluence tooling from ska-ser-skallop into this repository. Added python dependencies required by these tools.
* [AT-2200]
  * Added ska-oso-scripting dependency and made a number of adjustments to dependencies to allow package version resolution.
  * Added methods to generate TMC Assign, Configure, Scan payloads using oso-scripting
  * Bump ska-mid-itf-engineering tools to `0.10.4`
* [AT-3601]
  * Upgrade Tango Alarmhandler to `0.6.3`
* [AT-3629]
  * Upgrade Octopus frontend and backend to `0.4.8` and `0.4.1` respectively.
  * Add Mid ITF EDA API connection strings to Octopus config.

## 30.3.0
* [SKB-1253]
  * Upgrade Taranta to `2.18.6` - fix enum labels disappearing when devices are unavailable
* [AT-3637]
  * Upgrade SPFC to `0.5.0` - archiving on ChangeEvents enabled for all devices
* [AT-3636]
  * Expose tangodatabaseds using LoadBalancer service type (ska-tango-base made all DS ClusterIP by default)
* [AT-3631]
  * Upgrade tangogql in taranta-itf chart to `1.0.10`
* [AT-3630]
  * product updates
    * ska-csp-lmc-mid to `1.5.0`
    * ska-tango-base and ska-tango-util to `1.0.7`
    * ska-dish-lmc to `9.3.0`
    * ska-tango-taranta to `2.18.5`
* [AT-3590]
  * Upgrade Octopus to `0.3.0` and update config vars for Mid ITF staging environment
* [AT-3590]
  * Add basic staging alarmhandler config

## 30.2.0
* [AT-3547]
  * Upgrade SPFC deployer to `0.4.5`
* [AT-3580]
  * update aa-archiver-configs
* [AT-3602]
  * Upgrade ODA umbrella to `17.2.0`
  * Upgrade oso-integration to `2.0.2`
* [AT-3586]
  * Add OST Vault secret to deployment

## 30.1.0
* [AT-3538]
  * update EDA API to V0.0.12
* [AT-3511] & [AT-3512]
  * Create `testing` namespace and jobs for its deployment
  * Ensure OSO tools are enabled in the new namespace job's enablers
* [AT-3576]
  * Upgrade tangogql Ariadne to `1.0.10`
* [AT-3582]
  * Upgrade ska-tango-archiver to `5.0.2-rc.2` to resolve SKB-1224
* [AT-3577]
  * Set Mid ITF dish archiver configs to be pulled from main.
* [AT-3540]
  * Fixed sequence diagrammer so it no longer crashes. Removed dependency on jupyter-notebooks submodule
* [AT-3548]
  * Upgrade ODA umbrella to `17.1.0`
  * Upgrade oso-integration to `2.0.0`
  * Upgrade ska-tmc-assignresources schema to v2.4
* [AT-3534]
  * Use vault to set octopus credentials

## 30.0.1
* [AT-3560]
  * fixed sdp chart version to `x.y.z` format

## 30.0.0
* [AT-3486]
  * update taranta to `2.18.3`
  * update tangogql to `1.0.8`
* [AT-3560]
  * update sdp to `2.3.0`
  * update vis-receive to `8.1.0`
  * update dish-lmc to `9.3.0-rc.5`
* [AT-3475]
  * Fix container scan job failure on tagged pipelines
* [AT-3537]
  * update the following for new states & modes:
    * dish-lmc to `9.3.0-rc.3`
    * spfrx to `2.1.0`
    * tmc to `1.13.0`
    * csp to `1.4.0`
  * update CBF components to allow for PST testing:
    * cbf-tdc-mcs to `1.4.0`
    * cbf ec to `1.2.0`
    * ska-tmc-configure schema to v6.0
    * ska-csp-configurescan schema to v8.1
    * removed use of cbf ec dev image `1.1.10-dev.c5b25fbd3`
* [AT-3544]
  * change abs_change eda spec for spfrx voltages from 1mV to 5mV
* [AT-3541]
  * Upgrade Octopus to 0.1.72
* [AT-3435]
  * Add SKA036 EDA API deployment configuration and generate EDA API 0.0.12
* [AT-3515]
  * Add Octopus dependencies and configuration for Mid ITF.
  * Add deployment jobs for Octopus to Mid ITF.
* [AT-3533]
  * Corrections to dish EDA attributes to remove attributes not configured for push events

## 29.5.1
* [AT-3531]
  * Update reference to tm data source and path in the ska-mid chart values
    * Remove the keys from cspsubarrayleafnode and add keys to centralnode

## 29.5.0
* [SKB-1203]
  * Update tmc to 1.12.0
  * Fix incorrect phase wrap introduced with tmc v1.12.0 by pointing to the correct layout file in `assign_resources.json` instead of in the chart values file (possibly to be removed later)
  * Include these new keys in the bdd test step that updates the `assign_resources.json` file if overrides are provided
* [SDR-1616] & [AT-3484]
  * Bring OSO back into ska-mid (ska-oso-integration v1.0.0) for staging and integration namespaces
  * Update ODA umbrella to v14.0.4
* [ST-2701]
  * Added Helm chart caching to speed up k8s-testrunner execution.
* [SKB-1146]
  * Update default target in assign resource default payload to match target used currently for site observations.
  * Update assign resources payload method to dynamically set field_a target coordinates based on pointing target env vars.
* [AT-3456]
  * Add eda config generator snippet.
* [SKB-1174]
  * Integrate full release of ska-tango-archiver resolving SKB-1174 (5.0.1)
* [AT-3476]
  * Update csp-lmc to 1.3.0
* [AT-3503]
  * Add dish updated archiver configs for itf and staging and set multi ES configuration for the EDA

## 29.4.0
* [AT-3422]
  * Use updated SPFC deployer version 0.4.4:
    * Download binary artefacts as uploaded by updated SPFC builder
    * Update Tango version
    * Implement Tango archiving
    * Fixes for symbolic links of binaries
    * Fixes for file permissions
    * Fixes for configuration files
    * Delete downloaded artefacts after deployment
* [SKB-1174]
  * Integrated ska-tango-archiver v5.0.1-rc.2 which includes SKB-1174 resolution.

## 29.1.0
* [AT-3468]
  * Sped up deployment job completions - getting deployment config info using helm command
* [AT-3468]
  * Upgraded TMC to 1.9.0 and SPFRx console to 1.4.5
* [AT-3455]
  * Update Archiver Chart to v5.0.0
* [AT-3472]
  * Updated Taranta - 2.18.1
* [AT-3470]
  * New Engineering Tools image version in pipelines - 0.10.2
* [AT-3465]
  * Dish layout files can be chosen in tests using TELMODEL_SOURCE and DISH_LAYOUT_TELMODEL_PATH env vars.

## 29.0.0
* [AT-3463]
  * updated tango-base and tango-util charts to 1.0.4
* [AT-3377]
  * Fix bug in make targets which render test jobs for site.
* [AT-3462]
  * further layout file updates for ska001 ska036 and ska100

## 28.6.0
* [AT-3447]
  * Added WMS device
* [AT-3440]
  * update vis-receive to 6.2.0
* [AT-3431]
  * Added some new pytests and make targets for executing TMC commands individually.
  * Slightly refactored ska-mid-testing job template. 
* [AT-3444]
  * Update tmc to 1.9.0-rc.2 and update lock file
* [AT-3445]
  * CBF MCS 1.3.8 and engineering console 1.1.10 updates to fix skb-1075
* [AT-3451]
  * Create `ska-mid-cbf-system-parameters.json` for site, separate from the ITF one
* [MAP-502]
  * update cbf ec deployer image
* [AT-3454]
  * Update spfrx ec deployer to 1.4.4
* [AT-3459]
  * Update ska001 and ska100 layout files for delay calibrations
* [AT-3391]
  * Add EDA-Grafana Middlelayer chart along with build and deploy jobs.
* [AT-3420]
  * Enable the persistent deployment of the ODA db (not via the oso-integration chart) that does not rely on bitnami
* [AT-3377]
  * Make `DISH_IDS` configurable for `make test-e2e-kapb`
* [AT-3452]
  * Update tango base and util to v1.0.2

## 28.5.1
* [AT-3442]
  * Update SPFRx console version 1.4.1 -> 1.4.2
  * revert ska100 EDA config to the default config file

## 28.5.0
* [AT-3439]
  * update ska100 eda config file to have a single attribute of dishmode
* [AT-3438]
  * updated spfrx-deployer to 1.4.1
  * updated dish-lmc to 8.5.1

## 28.4.0
* [AT-3387]
  * Dish Archiver file updated to as working on ska001, ska036 and ska100 - some issues to resolve: spfc updates required to be deployed and filtering of high data rate attributes in dish-lmc software. high data rate dish structure controller attritubes currently omitted
* [AT-3428]
  * Update tangoGQL to 1.0.7
* [AT-3429]
  * Update cbf-tdc-mcs to 1.3.7
  
## 28.3.3
* [AT-3370]
  * Added two new multiscan tests.
  * Removed default insertion of nodeselector in sdp processing block parameters (SKB-1034 workaround)
* [AT-3414]
  * Fix kafka incorrectly deploying to the dishes via gitlab jobs
* [AT-3411]
  * Update DishLMC from 8.4.4 to 8.4.6
* [AT-3408]
  * Set the ska001 archive config file to include the same attributes as that for ska100.  This is an interim change pending finalisation of the dish config files.

## 28.3.2
* [AT-3395]
  * Updated mid-layout file for site tmdata/instrument/ska1_mid_aa/layout/mid-layout.json
* [AT-3402]
  * Updated SDP to 2.1.1
  * Updated Vis-receive to 6.1.2
* [AT-3410]
  * Disable all uses of ska-oso-integration chart (temporarily)
* [AT-3411]
  * Update `ska-dish-lmc` to v8.4.3 (28.3.2-rc.5) and then to v8.4.4 (28.3.2-rc.6)
* Updated test alarm handler test case to handle HealthState UNKNOWN and DEGRADED.

## 28.3.1
* [AT-3349]
  * Updated SPFC deployer - 0.4.1
  * Updated ska-tango-base & ska-tango-util - v0.4.24
  * Updated Taranta - v2.15.0 & AriadneGQL - v1.0.4

## 28.3.0
* [AT-3401]
  * Updated SDP to 2.1.0
  * Updated Vis Receive in tests/integration/resources/command_payloads/tmc to 6.1.1
  * Updated TMC to 1.6.0

## 28.2.0
* [AT-3360]
  * Move current TMC command payload "templates"/defaults (assign_resources.json, scan.json etc.) so that ska-mid repo is the source of truth for these "templates". 
* [SKB-812]
  * Updated alarm handler test cases with new testing API's.
  * Updated alarm handler chart to v0.6.0-rc.1.
* [SKB-1043]
  * Archwizard config fixed.
* [AT-3388] 
  * update SDP to 2.0.0
  * update vis-receive to 5.5.0 (in jupyter notebooks submodule)
* [SKB-1034]
  * Update test fixture to insert 'nodeselector' processing block parameter to schedule vis-receive pods only on za-itf-cloud03.
* [AT-3389]
  * Fixed bug causing staging SUT deployment to use test-pvc for DPD
* [AT-3390]
  * Updated CSP to v1.2.0
  * updated ska-mid-dish-spfrx-talondx-console to V1.3.0

## 28.1.0
* [AT-3384]
  * Update CBF TDC MCS and CBF engineering console to 1.3.5 and 1.1.6 respectively
* [AT-3371] 
  * Introduce DOWNLOAD_CBF_BITSTREAMS environment variable to allow selective download of CBF artefacts in SUT deployment jobs.

## 28.0.0
* [AT-3379]
  * Upgraded `ska-dish-lmc` to v8.4.1
  * Upgraded `ska-tango-base` and `ska-tango-util` charts to v0.4.23

## 27.3.1
* [AT-2932]
  * Add initial archiver configs for TMC central node
* [AT-2702]
  * Add `ska-oso-integration` (v 0.1.1) chart to `ska-mid` for OSO deployments
  * Update to `ska-mid-cbf-tdc-mcs` 1.3.4
  * Update to `ska-mid-cbf-engineering-console` 1.1.5
  * Use `ska-csp-lmc-mid` 1.2.0-rc.1
* [AT-3356]
  * Fixed bug causing tagged pipeline and feature branch deployments to be dependent on presence of test-pvc
* [AT-3253]
  * Fixed dpd deployment jobs post ska-mid chart refactor
* [AT-3343]
  * Made test-e2e-kapb target compatible on macbooks running GNU make 3.8
* [AT-3324]
  * Point ITF dish EDA config files to tag 27.3.0
* [AT-3341]
  * update the source of the ska-mid-cbf-system-parameters
* [AT-3354]
  * add EXPECTED_K_VALE as environment variable with default of 1
  * use it in tmc/conftest.py test to check loaded k-value equals the one in tmdata
* [AT-3361]
  * Update TMC to 1.5.0 and rollback the dataproduct dashboard to 0.8.0

## 27.3.0
* [AT-3289]
  * Update Updated SPFC deployer
* [AT-3306]
  * Add new E2E test which does not call telescope OFF at the end
  * TelescopeON only called if telescope is not already ON
* [AT-3314]
  * Update AssignResources and ReleaseResources calls in conftest.py to invoke central node instead of subarray node
* [AT-3311]
  * Extend EDA config to all 4 ITF dishes
* [AT-3296]
  * Update SDP to 1.2.3 and dish-lmc to 8.1.0
    * This also required a vis-receive update to 5.4.3 (in submodule)
    * As well as tango utils and tango base to upgrade to 0.4.22
* [AT-3320]
  * Update Jupyter Notebook to change to the sdp assign resources schema to 1.0
  * Update Chart for TMC Revision 1.4
* [AT-3340]
  * Create vcc-config-parameters file in repo (copied from telmodel-data repo)
  
## 27.1.0
* [MAP-377]
  * Add OS shutdown command to gracefully shut down the talon boards prior to powering off the LRU
* [AT-3276] 
  * Fix bug in teardown tool occuring when tearing dishes down from dish mode Operate
* [AT-3272] 
  * change top level domain of DB host for archiver config
* [AT-2992] 
  * Fix bug collecting dish logs during scheduled pipeline runs
* [AT-3261] 
  * Add bitstream checksum based CBF firmware compatibility test
  * Extend smoke test tooling for KAPB and pickup talon IPs automatically in KAPB
* [AT-3269] 
  * Add spfrx firmware compatibility test
* [AT-3242] 
  * Add E2E BDD test for executing a scan with data generated using CBF BITE
  * Enable execution of the test in the KAPB
* [AT-2934] 
  * Add basic deployment health smoke tests
* [AT-3318]
  * Update of ska-mid-dish-spfrx-talondx-console to 1.1.0
  
## 27.0.0
* [AT-3260] 
  * no more turning TalonLRUs off and on during pipeline runs
* [AT-3254]
  * Fixed SPFC image version used in deployer chart
* [AT-3274]
  * update SDP to 1.2.1
* [AT-3258]
  * Upgraded Engineering Console versions for SPFRx and CBF Talon boards, for upgrading QSPI versions
* [AT-2936] & [AT-3026]
  * Created `ska-mid` chart as a single consolidated chart and adjusted gitlab pipelines and other references accordingly
  * Removed `ska-mid-itf-sut`, `dish-lmc`, `dish-structure-simulators`, `ska-db-oda-mid-itf`, `ska-mid-itf-dpd` chart folders
  * Created `values_diff_merge.py` script for helping combine two values files
  * Removed `datacentres` folder and subfolders - no longer needed in this repo
* [AT-3241]
  * Patch Taranta version
* [AT-2968]
  * Add flags to enable relative timestamps (default enabled) and absolute timestamps (default disabled) to generated sequence diagrams
* [AT-2950]
  * Add oci-image-build-testing job to publish ska-mid-testing image
  * Use engineering console v0.10.0 in pipelines and devcontainer
* [AT-2676]
  * Add smoke test to verify FPGA bitstream compatibility with FPGA firmware ("QSPI")
* [AT-3029]
  * Update SPFC deployer version to 0.2.4
* [AT-3031]
  * Log container version information before running test jobs in the pipelines
* [AT-3256]
  * Add rule to exclude `oci-image-publish` jobs from our (tagged) pipelines
* [AT-3250]
  * from Jupyter notebooks submodule update:
    * Updated vis receive to 5.4.0
    * Updated coordinates to correct error of Polaris Australis (field a in assign resources)
    * Updated telmodel source uri to change from ska-mid-itf to ska-mid
  * updated SDP to 1.2.0 and ska-sdp-qa values to not use vault
  
## 26.4.0
* [AT-3238]
  * Upload Xray test results to Test Executions in the XTP project instead of AT project
* [AT-3179]
  * [Updated Dish locations and VisRx in AssignResources JSON]
* [AT-2977]
  * Upgraded MCS 1.3.2
* [AT-3168]
  * Upgraded Taranta to 2.14.1
* [AT-2782]
  * Added Hardware in the loop XRay tests that upload results to confluence page.
* [AT-3002]
  * Upgraded CBF MCS to 1.3.1 and SDP to 1.1.2
  * Added exception handling for cspmasterleafnode.dishvccconfig check
  * Removed override of global.dish_suffix in SUT values
* [AT-3033]
  * Updated TMC version to 1.0.0.

## 26.3.0
* [AT-2966]
  * Modified Spookd Values to move resources to cloud04
* [AT-2880]
  * End-to-end test improvements
* [AT-2925]
  * Upgraded Taranta, Tango Base, Tango Util charts
* [SDR-1415]
  * New TMC dashboards
* [AT-2682]
  * Check CBF ON state in end-to-end test
* [AT-2874]
  * Use SPFC deployer v0.2.3 and include SKA036 archiver config
* [AT-2880]
  * Store SUT and Dish Kubernetes pod logs as artifacts during SW and HW test runs
  * Command configuration files stored as artifacts during SW and HW test runs
  * Use DISH_IDS environment variable to set receptors in E2E BDD tests
* [AT-2938]
  * Add ska-mid-testing chart containing Kubernetes resources which enable E2E testing in the KAPB

## 26.1.2
* [SKB-850]
  * Re-enable taranta

## 26.1.1
* [AT-2912]
  * Added ska-mid-cbf-tdc-tmleafnode chart to enable CBF verification tests. Disabled by default.
* [AT-2917]
  * Upgraded CSP to v1.0.1

## 26.1.0
* [AT-2906]
  * TMC name changes (ADR-9)
  * dish leafnode naming fixes (ADR-9)
  * alarm rules in tests with new names (ADR-9)
  * Upgraded TMC
  * Upgraded CBF.MCS and CBF.EC
  * Upgraded Archiver
  * Disabled Taranta (temporary - SKB-850)
  * Disabled TangoGQL (temporary - SKB-850)
  * Disabled CIA (temporary - SKB-850)
  * Disabled all tests except end2end test until name changes are incorporated into Skallop (ADR-9)
* [AT-2897]
  * Upgraded Telescope Model to work with latest product versions

## 26.0.0
* [AT-2856]
  * upgraded and pulled newly-named DPD chart to 0.10.0
* [AT-2811]
  * no longer creating our own PVC in DPD namespace - manage via Helm only
* [AT-2855]
  * upgraded CSP.LMC to 1.0.0 and removed DishLMC custom image override
* [AT-2843]
  * store command config strings as CI job artefacts

## 25.6.3
* [AT-2354]
  * Output links to Grafana dashboards and Kibana logs for the SUT namespace whenever integration-test is called
* [AT-2611]
  * Updated Ansible scripts with most recent users of the ITF jump host and corrected SPFRx network configurations
* [AT-2766]
  * SKB-606 resolutions:
                Bumped TMC to v0.25.0;
                Bumped SPFRx deployer to v0.5.0;
                Bumped DishLMC chart to v7.0.0;
                Added DishLMC patch image version 7.0.0-dev.ca11be44a (temporary workaroud);
                Removed CSP SubarrayLeafnode patch image (workaround)

* [AT-2805]
  * Gitlab e2e test job targets one specific test
* [AT-2612]
  * PlantUML Sequence diagrammes generated while using Notebooks and during CI pipeline tests, saved with artefacts
* [AT-2726]
  * Added pod to SDP namespace to check if PVC is available;
              also moved PVC patch info

## 25.6.2
* [AT-2647]
  * Split end-to-end tests - ON and OFF commands now separated from Observation sequences

## 25.6.1
* [REL-1963]
  * fixed non-functional deployment of MultiDB Taranta

## 25.6.0
* [AT-2756]
  * updated Tango Util & Tango Base charts
* [AT-2584]
  * MultiDB Taranta support

## 25.5.0
* [AT-2726]
  * Fixed SDP PVC patch Yaml file with correct labelling of PVC.

## 25.4.0
* [AT-2624]
  * Readthedocs YAML updates
* [AT-2586]
  * Improved Telescope Teardown procedure
* [AT-2649]
  * Parameterised more End-to-end Test variables
* [AT-2582]
  * Fixed zero-delay co-ordinates

## 25.3.0

* [AT-2487]
  * fixed pipeline dependency chain
* [AT-2487]
  * added two receptors - we now have four-receptor deployments available
* [AT-2306]
  * Telescope Teardown tool added, along with improved pipeline tooling
* [AT-2569]
  * Four-receptor e2e test in automated pipelines
* [MAP-229] & [MAP-212]
  * Validation of ADR-99 updates, MCS & Engineering Console version bumps and DishLMC upgrades validated
* [AT-2620]
  * Taranta upgrades
* [AT-2582]
  * (untested) Zero Delay Receptor layout pulled into CSPSubarrayLeafnode values file
* [SKB-707]
  * Added documentation related to testing
* [AT-2584]
  * (untested) FluxCD services added for SKA063
* [AT-2526]
  * Skipped failing alarmhandler tests and added SPFC deployment for DishLMC (POC)
* [AT-2533]
  * Vis receive script updates
* [AT-2502]
  * Upgraded deployment in ITF to four-receptor system with hardware enabled
* [AT-2387]
  * Gitlab pipeline fixes and improvements

## 24.4.1

* [AT-2350]
  * Updated Jupyter Notebook
* [BANG-635]
  * Added FluxCD Deployment mechanism for deploying DishLMC to VM and KDRA Dish SKA063 from release branch
* [SP-4666]
  * Linting fix
* [AT-2202]
  * Deployment steps link added to README

## 24.4.0

* [AT-2409]
  * Enabled EDA Deployment in staging environment
* [AT-2346]
  * Added optional SPFC deployment to pipelines
* [MAP-166]
  * Official Releases updated for TMC, CSP.LMC, DishLMC and E2E BDD test updated to accommodate these changes
* [AT-2311]
  * Updated Taranta Dashboards for major products; added Dish Dashboard updating script

## 24.3.1

* [AT-2391]
  * Updated engineering tools version to accomodate for non semver compliant version numbers in the dependency checker tool

## 24.3.0

* [AT-2367]
  * Updated Jupyter Notebooks to latest stable hash
* [AT-2307]
  * Manual E2E pipeline job testing the staging deployment on-demand and on a schedule, minor fixes and updates
* [AT-2359]
  * Added SPFC deployment in-the-loop for DishLMC namespaces, set to true for SKA063 namespace by default (but with no SPFRx HW), in the Mid ITF cluster
* [AT-2333]
  * Updated Engineering Tools image version
* [AT-2329]
  * Added SPFC to list of devices for exclusive-use management
* [AT-2249]
  * Added BDD Test for end-to-end signal chain verification via TMC, including upgrades, fixes and updates.

## 24.1.1

* [REL-1722]
  * fixed submodule URLs

## 24.1.0

* [AT-2270]
  * bumped SPFRx deployer version
* [AT-2268]
  * fixed SDP PVC deployment & destroy issue
* [STS-1128]
  * upgraded Makefiles - now with long-help

## 23.5.0

* [REL-1679]
  * Patched TMC, CSP.LMC & CBF.MCS with dev images used, downgraded CBF Engineering Console, Tango Archiver bump, Fixed EDA deployment

## 23.4.1

* [AT-2226]
  * Found a stable combination of software versions (and patches) which allow e2e telescope testing via TMC

## 23.4.1

* [SKB-471]
  * Improved consumption of nr_of_subarrays in pytests
* [AT-2213]
  * Bumped versions: talondx-console -> 0.3.2, csp-lmc-mid -> 0.23.1, tmc-mid -> 0.21.2, ska-ser-skallop -> 2.31.3
* [AT-2216]
  * PVC namespace set incorrectly for vis receive pods

## 23.4.0

* [AT-2213]
  * no longer removing failed deployments - this is a big risk
* [AT-2213]
  * Bumped DishLMC to 4.1.0 and use custom dishsimulators with speeds never seen before
* [AT-2213]
  * put back the TMC Dishleafnode patch image
* [AT-2213]
  * automated chart version update for Mid ITF chart

## 23.3.1

* [AT-2188]
  * upgraded DishLMC to 4.0.0
* [AT-2186]
  * Indicate CBF in-the-loop on Grafana and avoid deploying Engineering Console unless CBF is in-the-loop

## 23.3.0

* [MAP-102]
  * updated Mid CBF now allows 2 FSPs to be used, updated MCS and Eng Console, latest SDP, latest SPFRx TalonDx Console
* [AT-2109]
  * SUT configuration now with PBS names for Charts instead of chart-names
* [AT-2173]
  * Jupyter Notebooks submodule added
* [AT-2181]
  * TMC patch removed
* [AT-2181]
  * Various chart versions updated, SUT chart renamed
* [AT-2173]
  * Publishing DPD umpbrella chart
* [AT-2173]
  * Update Engineering Console image

## 23.2.1

* [AT-2139]
  * Added TMC Mid patch image and DishLMC upgrade for TrackTable delay fix (SKB-419).
  
## 23.2.0

* [AT-2122]
  * DPD is deployed with the correct PVC name and can therefore correctly access the shared data products volume
* [AT-2158]
  * Bumped mid-dish-spfrx-talondx-console version to 0.3.1
* [AT-2142]
  * ska-mid-cbf-engineering-console deployment is disabled by default and is only deployed when the CBF_HW_IN_THE_LOOP environment variable is set to true

## 23.1.1

* [AT-2130]
  * Bumped Taranta and TangoGQL versions to 2.10.2 and 1.4.3 respectively

## 23.1.0

* [AT-2127]
  * Added k8s-wait in dish-lmc deployment to wait for spfrx pods in the namespace to be ready
  [AT-2130]
  * Bumped Taranta and TangoGQL versions to 2.10.1 and 1.4.1 respectively
  [AT-2069]
  * Removed Test equipment deployments (moved to ska-mid-itf-environments repository)
  [AT-2077]
  * Fixed error in reading talondx console version in the dependency graph generated on the automated test reports page

## 23.0.1

* [AT-2115]
  * patched Engineering Tools to 0.9.1

## 23.0.0

* [REL-1564]
  * bumped to first major release for PI 23
* [AT-2111]
  * Patched TMC SDPSubarrayLeafnode image
* [AT-2111]
  * patched DishLMC image to Gitlab Registry version to use interim ICD patch

## 22.6.0

* [REL-1521]
  * rollback of ODA and first release of last PI22 Sprint

## 22.0.1

* [AT-2044]
  * Use engineering console version 0.10.6 to mitigate SKB-352.

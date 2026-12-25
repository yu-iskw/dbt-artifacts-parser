#
#  Licensed to the Apache Software Foundation (ASF) under one or more
#  contributor license agreements.  See the NOTICE file distributed with
#  this work for additional information regarding copyright ownership.
#  The ASF licenses this file to You under the Apache License, Version 2.0
#  (the "License"); you may not use this file except in compliance with
#  the License.  You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#
import os

import pytest
import yaml
from pydantic import ValidationError

from dbt_artifacts_parser import parser
from dbt_artifacts_parser.parsers.catalog.catalog_v1 import CatalogV1
from dbt_artifacts_parser.parsers.freshness.freshness_v0 import FreshnessV0
from dbt_artifacts_parser.parsers.manifest.manifest_v12 import ManifestV12
from dbt_artifacts_parser.parsers.run_results.run_results_v6 import RunResultsV6
from dbt_artifacts_parser.parsers.sources.sources_v3 import SourcesV3
from dbt_artifacts_parser.utils import get_project_root


@pytest.mark.parametrize(
    "version,path",
    [
        (
            "v1",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "catalog",
                "v1",
                "jaffle_shop",
                "catalog.json",
            ),
        ),
        (
            "v1",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "catalog",
                "v1",
                "jaffle_shop",
                "catalog_1.11.json",
            ),
        ),
        (
            "v1",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "catalog",
                "v1",
                "jaffle_shop",
                "catalog_1.12.json",
            ),
        ),
    ],
)
class TestCatalogParser:
    def test_parse_catalog(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            catalog_dict = yaml.safe_load(fp)
            catalog_obj = parser.parse_catalog(catalog_dict)
        assert (
            catalog_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/catalog/{version}.json"
        )

    def test_parse_catalog_specific(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            catalog_dict = yaml.safe_load(fp)
            catalog_obj = getattr(parser, f"parse_catalog_{version}")(catalog_dict)
        assert (
            catalog_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/catalog/{version}.json"
        )


@pytest.mark.parametrize(
    "version,path",
    [
        (
            "v1",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v1",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v2",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v2",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v3",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v3",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v4",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v4",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v5",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v5",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v6",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v6",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v7",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v7",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v8",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v8",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v8",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v8",
                "jaffle_shop_at_1_4_3",
                "manifest.json",
            ),
        ),
        (
            "v9",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v9",
                "jaffle_shop_at_1.5rc1",
                "manifest.json",
            ),
        ),
        (
            "v10",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v10",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v11",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v11",
                "jaffle_shop",
                "manifest.json",
            ),
        ),
        (
            "v12",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v12",
                "jaffle_shop",
                "manifest_1.8.json",
            ),
        ),
        (
            "v12",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v12",
                "jaffle_shop",
                "manifest_1.9.json",
            ),
        ),
        (
            "v12",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v12",
                "jaffle_shop",
                "manifest_1.10.json",
            ),
        ),
        (
            "v12",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v12",
                "jaffle_shop",
                "manifest_1.11.json",
            ),
        ),
        (
            "v12",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "manifest",
                "v12",
                "jaffle_shop",
                "manifest_1.12.json",
            ),
        ),
    ],
)
class TestManifestParser:
    def test_parse_manifest(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
            manifest_obj = parser.parse_manifest(manifest_dict)
        assert (
            manifest_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/manifest/{version}.json"
        )

    def test_parse_manifest_specific(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
            manifest_obj = getattr(parser, f"parse_manifest_{version}")(manifest_dict)
        assert (
            manifest_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/manifest/{version}.json"
        )


@pytest.mark.parametrize(
    "version,path",
    [
        (
            "v1",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v1",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v2",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v2",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v3",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v3",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v4",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v4",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v5",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v5",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v6",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v6",
                "jaffle_shop",
                "run_results.json",
            ),
        ),
        (
            "v6",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v6",
                "jaffle_shop",
                "run_results_1.11.json",
            ),
        ),
        (
            "v6",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "run_results",
                "v6",
                "jaffle_shop",
                "run_results_1.12.json",
            ),
        ),
    ],
)
class TestRunResultsParser:
    def test_parse_run_results(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            run_results_dict = yaml.safe_load(fp)
            run_results_obj = parser.parse_run_results(run_results_dict)
        assert (
            run_results_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/run-results/{version}.json"
        )

    def test_parse_run_results_specific(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            run_results_dict = yaml.safe_load(fp)
            run_results_obj = getattr(parser, f"parse_run_results_{version}")(
                run_results_dict
            )
        assert (
            run_results_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/run-results/{version}.json"
        )


# TODO add fixtures of sources.json
# @pytest.mark.parametrize("version", ["v1", "v2", "v3"])
# class TestSourcesParser:
#     def test_parse_sources(self, version):
#         path = os.path.join(
#             get_project_root(),
#             "tests",
#             "resources",
#             version,
#             "jaffle_shop",
#             "sources.json",
#         )
#         with open(path, "r", encoding="utf-8") as fp:
#             sources_dict = yaml.safe_load(fp)
#             sources_obj = parser.parse_sources(sources_dict)
#         assert (
#             sources_obj.metadata.dbt_schema_version
#             == f"https://schemas.getdbt.com/dbt/sources/{version}.json"
#         )

#     def test_parse_sources_specific(self, version):
#         path = os.path.join(
#             get_project_root(),
#             "tests",
#             "resources",
#             version,
#             "jaffle_shop",
#             "sources.json",
#         )
#         with open(path, "r", encoding="utf-8") as fp:
#             sources_dict = yaml.safe_load(fp)
#             sources_obj = getattr(parser, f"parse_sources_{version}")(sources_dict)
#         assert (
#             sources_obj.metadata.dbt_schema_version
#             == f"https://schemas.getdbt.com/dbt/sources/{version}.json"
#         )


@pytest.mark.parametrize(
    "version,path",
    [
        (
            "v0",
            os.path.join(
                get_project_root(),
                "tests",
                "resources",
                "freshness",
                "v0",
                "jaffle_shop",
                "freshness.json",
            ),
        ),
    ],
)
class TestFreshnessParser:
    def test_parse_freshness(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            freshness_dict = yaml.safe_load(fp)
            freshness_obj = parser.parse_freshness(freshness_dict)
        assert (
            freshness_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/freshness/{version}.json"
        )
        assert freshness_obj.metadata.dbt_version.startswith("2.")
        assert isinstance(freshness_obj, FreshnessV0)
        assert freshness_obj.results[0].status.value == "Pass"

    def test_parse_freshness_specific(self, version, path):
        with open(path, "r", encoding="utf-8") as fp:
            freshness_dict = yaml.safe_load(fp)
            freshness_obj = getattr(parser, f"parse_freshness_{version}")(
                freshness_dict
            )
        assert (
            freshness_obj.metadata.dbt_schema_version
            == f"https://schemas.getdbt.com/dbt/freshness/{version}.json"
        )
        assert isinstance(freshness_obj, FreshnessV0)


class TestDbtVersionDoesNotSelectParser:
    def test_parse_catalog_with_dbt_2_version_uses_catalog_v1(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "catalog",
            "v1",
            "jaffle_shop",
            "catalog_1.12.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            catalog_dict = yaml.safe_load(fp)
        catalog_dict["metadata"]["dbt_version"] = "2.0.5"
        catalog_obj = parser.parse_catalog(catalog_dict)
        assert isinstance(catalog_obj, CatalogV1)
        assert catalog_obj.metadata.dbt_version == "2.0.5"
        assert (
            catalog_obj.metadata.dbt_schema_version
            == "https://schemas.getdbt.com/dbt/catalog/v1.json"
        )


class TestFusionSourcesV3StatusCompatibility:
    def test_parse_sources_normalizes_pascal_case_status(self):
        sources_dict = {
            "metadata": {
                "dbt_schema_version": "https://schemas.getdbt.com/dbt/sources/v3.json",
                "dbt_version": "2.0.5",
                "generated_at": "2026-08-28T00:00:00.000000Z",
                "invocation_id": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                "env": {},
            },
            "results": [
                {
                    "unique_id": "source.jaffle_shop.jaffle_shop.orders",
                    "max_loaded_at": "2026-08-27T23:30:00+00:00",
                    "snapshotted_at": "2026-08-28T00:00:00+00:00",
                    "max_loaded_at_time_ago_in_s": 1800,
                    "status": "Pass",
                    "criteria": {
                        "warn_after": {"count": 12, "period": "hour"},
                        "error_after": {"count": 24, "period": "hour"},
                    },
                    "adapter_response": {},
                    "timing": [{"name": "execute"}],
                    "thread_id": "Thread-1",
                    "execution_time": 0.05,
                }
            ],
            "elapsed_time": 0.2,
        }
        sources_obj = parser.parse_sources(sources_dict)
        assert isinstance(sources_obj, SourcesV3)
        assert sources_obj.results[0].status.value == "pass"
        assert sources_dict["results"][0]["status"] == "Pass"


class TestFallbackToLatest:
    def test_parse_manifest_unsupported_raises_by_default(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "manifest",
            "v12",
            "jaffle_shop",
            "manifest_1.11.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
        manifest_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/manifest/v99.json"
        )
        with pytest.raises(ValueError, match="Not a manifest.json"):
            parser.parse_manifest(manifest_dict)

    def test_parse_manifest_fallback_to_latest(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "manifest",
            "v12",
            "jaffle_shop",
            "manifest_1.11.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
        manifest_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/manifest/v99.json"
        )
        manifest_dict["future_only_field"] = "ignored"
        with pytest.warns(UserWarning, match="falling back to latest"):
            manifest_obj = parser.parse_manifest(manifest_dict, fallback_to_latest=True)
        assert isinstance(manifest_obj, ManifestV12)
        assert (
            manifest_obj.metadata.dbt_schema_version
            == "https://schemas.getdbt.com/dbt/manifest/v99.json"
        )

    def test_parse_manifest_fallback_wrong_artifact_type_raises(self):
        catalog = {
            "metadata": {
                "dbt_schema_version": "https://schemas.getdbt.com/dbt/catalog/v99.json"
            },
            "nodes": {},
            "sources": {},
        }
        with pytest.raises(ValueError, match="Not a manifest.json"):
            parser.parse_manifest(catalog, fallback_to_latest=True)

    def test_parse_catalog_fallback_to_latest(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "catalog",
            "v1",
            "jaffle_shop",
            "catalog.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            catalog_dict = yaml.safe_load(fp)
        catalog_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/catalog/v99.json"
        )
        catalog_dict["future_only_field"] = "ignored"
        with pytest.warns(UserWarning, match="falling back to latest"):
            catalog_obj = parser.parse_catalog(catalog_dict, fallback_to_latest=True)
        assert isinstance(catalog_obj, CatalogV1)

    def test_parse_run_results_fallback_to_latest(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "run_results",
            "v6",
            "jaffle_shop",
            "run_results.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            run_results_dict = yaml.safe_load(fp)
        run_results_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/run-results/v99.json"
        )
        with pytest.warns(UserWarning, match="falling back to latest"):
            run_results_obj = parser.parse_run_results(
                run_results_dict, fallback_to_latest=True
            )
        assert isinstance(run_results_obj, RunResultsV6)

    def test_parse_sources_fallback_to_latest(self):
        sources_dict = {
            "metadata": {
                "dbt_schema_version": "https://schemas.getdbt.com/dbt/sources/v99.json"
            },
            "results": [],
            "elapsed_time": 0.0,
            "future_only_field": "ignored",
        }
        with pytest.warns(UserWarning, match="falling back to latest"):
            sources_obj = parser.parse_sources(sources_dict, fallback_to_latest=True)
        assert isinstance(sources_obj, SourcesV3)

    def test_parse_freshness_fallback_to_latest(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "freshness",
            "v0",
            "jaffle_shop",
            "freshness.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            freshness_dict = yaml.safe_load(fp)
        freshness_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/freshness/v99.json"
        )
        freshness_dict["future_only_field"] = "ignored"
        with pytest.warns(UserWarning, match="falling back to latest"):
            freshness_obj = parser.parse_freshness(
                freshness_dict, fallback_to_latest=True
            )
        assert isinstance(freshness_obj, FreshnessV0)

    def test_parse_manifest_fallback_preserves_allowed_config_extras(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "manifest",
            "v12",
            "jaffle_shop",
            "manifest_1.11.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
        manifest_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/manifest/v99.json"
        )
        manifest_dict["future_only_field"] = "ignored"
        node_id = "model.jaffle_shop.stg_products"
        manifest_dict["nodes"][node_id]["config"]["custom_team_key"] = "analytics"
        with pytest.warns(UserWarning, match="falling back to latest"):
            manifest_obj = parser.parse_manifest(manifest_dict, fallback_to_latest=True)
        assert "future_only_field" not in manifest_obj.model_dump()
        node = manifest_obj.nodes[node_id]
        assert node.config.model_extra["custom_team_key"] == "analytics"

    def test_parse_manifest_fallback_raises_on_incompatible_required_fields(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "manifest",
            "v12",
            "jaffle_shop",
            "manifest_1.11.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
        manifest_dict["metadata"]["dbt_schema_version"] = (
            "https://schemas.getdbt.com/dbt/manifest/v99.json"
        )
        del manifest_dict["nodes"]
        with pytest.warns(UserWarning, match="falling back to latest"):
            with pytest.raises(ValidationError):
                parser.parse_manifest(manifest_dict, fallback_to_latest=True)


def _manifest_v12_with_macros(macros: dict) -> dict:
    return {
        "metadata": {
            "dbt_schema_version": "https://schemas.getdbt.com/dbt/manifest/v12.json",
            "dbt_version": "1.11.8",
        },
        "nodes": {},
        "sources": {},
        "macros": macros,
        "docs": {},
        "exposures": {},
        "metrics": {},
        "groups": {},
        "selectors": {},
        "disabled": {},
        "parent_map": {},
        "child_map": {},
        "group_map": {},
        "saved_queries": {},
        "semantic_models": {},
        "unit_tests": {},
    }


class TestManifestV12DbtPatchCompatibility:
    def test_parse_manifest_v12_accepts_macro_config_and_javascript(self):
        unique_id = "macro.example.generate_schema_name"
        manifest = _manifest_v12_with_macros(
            {
                unique_id: {
                    "name": "generate_schema_name",
                    "resource_type": "macro",
                    "package_name": "example",
                    "path": "macros/generate_schema_name.sql",
                    "original_file_path": "macros/generate_schema_name.sql",
                    "unique_id": unique_id,
                    "macro_sql": (
                        "{% macro generate_schema_name(custom_schema_name, node) %}"
                        "{{ custom_schema_name }}"
                        "{% endmacro %}"
                    ),
                    "config": {
                        "meta": {},
                        "docs": {"show": True, "node_color": None},
                    },
                    "supported_languages": ["sql", "python", "javascript"],
                }
            }
        )
        parsed = parser.parse_manifest_v12(manifest)
        macro = parsed.macros[unique_id]
        assert macro.config is not None
        assert macro.config.meta == {}
        assert macro.config.docs is not None
        assert macro.config.docs.show is True
        assert macro.config.docs.node_color is None
        languages = [language.value for language in macro.supported_languages]
        assert languages == ["sql", "python", "javascript"]
        dispatched = parser.parse_manifest(manifest)
        assert dispatched.macros[unique_id].config is not None

    def test_parse_manifest_v12_accepts_javascript_on_1_12_fixture(self):
        path = os.path.join(
            get_project_root(),
            "tests",
            "resources",
            "manifest",
            "v12",
            "jaffle_shop",
            "manifest_1.12.json",
        )
        with open(path, "r", encoding="utf-8") as fp:
            manifest_dict = yaml.safe_load(fp)
        parsed = parser.parse_manifest_v12(manifest_dict)
        macro = parsed.macros["macro.dbt.materialization_function_default"]
        languages = [language.value for language in macro.supported_languages]
        assert "javascript" in languages
        assert macro.config is not None
        assert macro.config.docs is not None

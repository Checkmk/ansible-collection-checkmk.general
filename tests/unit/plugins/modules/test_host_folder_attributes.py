#!/usr/bin/env python
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import json
import os
import secrets
from copy import deepcopy
from unittest.mock import MagicMock, patch

import pytest
from ansible_collections.checkmk.general.plugins.module_utils.api import CheckmkAPI
from ansible_collections.checkmk.general.plugins.module_utils.types import RESULT
from ansible_collections.checkmk.general.plugins.modules import folder, host

# Checkmk Werk #20077 omits the pass phrases from GET responses.
SNMP_V3 = {
    "type": "v3_auth_privacy",
    "auth_protocol": "SHA-2-256",
    "security_name": "monitoring",
    "privacy_protocol": "AES-128",
}


@pytest.fixture(autouse=True)
def credentials(monkeypatch):
    for key in (
        "API_USER",
        "API_SECRET",
        "AUTH_PASSWORD",
        "PRIVACY_PASSWORD",
        "COMMUNITY",
    ):
        monkeypatch.setenv("TEST_" + key, secrets.token_hex(16))


def _run(plugin, current, requested, extended=True, check_mode=False):
    writes = []

    def fetch(self, code_mapping, endpoint, method, data=None):
        if method == "GET":
            extensions = {"attributes": dict(current, meta_data={})}
            if plugin is host:
                extensions.update(folder="/", is_cluster=False)
            content = json.dumps({"title": "linux", "extensions": extensions})
            return RESULT(200, "Found", content, "etag", False, False)
        writes.append((method, deepcopy(data)))
        return RESULT(200, "Modified", "{}", "", True, False)

    module = MagicMock()
    module.check_mode = check_mode
    module._verbosity = 0
    module.params = {
        "server_url": "https://localhost",
        "site": "mysite",
        "api_user": os.environ["TEST_API_USER"],
        "api_secret": os.environ["TEST_API_SECRET"],
        "state": "present",
        "extended_functionality": extended,
        "update_attributes": requested,
    }
    if plugin is host:
        module.params.update(name="myhost", folder="/")
    else:
        module.params.update(path="/linux")

    with patch.object(plugin, "AnsibleModule", return_value=module):
        with patch.object(CheckmkAPI, "_fetch", fetch):
            plugin.run_module()

    module.fail_json.assert_not_called()
    result = module.exit_json.call_args.kwargs
    assert not result["failed"]
    return writes, result["changed"]


@pytest.fixture(params=[host, folder], ids=["host", "folder"])
def plugin(request):
    return request.param


def _put(plugin, attributes):
    data = {"update_attributes": attributes}
    if plugin is folder:
        data["title"] = "linux"
    return [("PUT", data)]


def test_update_sends_only_requested_attributes(plugin):
    current = {
        "tag_criticality": "test",
        "labels": {"env": "prod"},
        "snmp_community": SNMP_V3,
        "management_snmp_community": SNMP_V3,
        "management_ipmi_credentials": {"username": "monitoring"},
    }
    requested = {"tag_criticality": "prod", "labels": {"team": "ops"}}
    original = deepcopy(requested)
    updated = {"tag_criticality": "prod", "labels": {"env": "prod", "team": "ops"}}

    assert _run(plugin, current, requested) == (_put(plugin, updated), True)
    assert requested == original
    assert _run(plugin, dict(current, **updated), requested) == ([], False)


@pytest.mark.parametrize("key", ["snmp_community", "management_snmp_community"])
@pytest.mark.parametrize("include_type", [False, True])
def test_explicit_snmp_update_omits_other_credentials(plugin, key, include_type):
    current = {"snmp_community": SNMP_V3, "management_snmp_community": SNMP_V3}
    passwords = {
        "auth_password": os.environ["TEST_AUTH_PASSWORD"],
        "privacy_password": os.environ["TEST_PRIVACY_PASSWORD"],
    }
    if include_type:
        passwords["type"] = SNMP_V3["type"]
    expected = _put(plugin, {key: dict(SNMP_V3, **passwords)})
    assert _run(plugin, current, {key: passwords}) == (expected, True)


@pytest.mark.parametrize("key", ["snmp_community", "management_snmp_community"])
def test_snmp_type_change_replaces_v3_with_community(plugin, key):
    requested = {"type": "v1_v2_community", "community": os.environ["TEST_COMMUNITY"]}
    expected = _put(plugin, {key: deepcopy(requested)})
    assert _run(plugin, {key: SNMP_V3}, {key: requested}) == (expected, True)


@pytest.mark.parametrize("key", ["snmp_community", "management_snmp_community"])
@pytest.mark.parametrize("from_community", [True, False])
def test_snmp_type_change_drops_community_or_privacy_fields(
    plugin, key, from_community
):
    current = (
        {"type": "v1_v2_community", "community": os.environ["TEST_COMMUNITY"]}
        if from_community
        else SNMP_V3
    )
    requested = {
        "type": "v3_auth_no_privacy",
        "auth_protocol": "SHA-2-256",
        "security_name": "monitoring",
        "auth_password": os.environ["TEST_AUTH_PASSWORD"],
    }
    expected = _put(plugin, {key: deepcopy(requested)})
    assert _run(plugin, {key: current}, {key: requested}) == (expected, True)


def test_disabled_extended_functionality_does_not_merge_labels(plugin):
    current = {"labels": {"env": "prod"}, "snmp_community": SNMP_V3}
    requested = {"labels": {"team": "ops"}}
    assert _run(plugin, current, requested, extended=False) == (
        _put(plugin, requested),
        True,
    )


def test_check_mode_does_not_write_attributes(plugin):
    current = {"labels": {"env": "prod"}, "snmp_community": SNMP_V3}
    assert _run(plugin, current, {"labels": {"team": "ops"}}, check_mode=True) == (
        [],
        True,
    )

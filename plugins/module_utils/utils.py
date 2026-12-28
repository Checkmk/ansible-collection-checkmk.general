#!/usr/bin/env python
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# Copyright: (c) 2023, Marcel Arentz <gdspd_you@open-one.de>
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

# Ensure compatibility to Python2
from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ansible.module_utils.basic import env_fallback
from ansible.module_utils.common.dict_transformations import dict_merge
from ansible_collections.checkmk.general.plugins.module_utils.types import RESULT


def base_argument_spec():
    return dict(
        server_url=dict(
            type="str",
            required=True,
            fallback=(env_fallback, ["CHECKMK_VAR_SERVER_URL"]),
        ),
        site=dict(
            type="str", required=True, fallback=(env_fallback, ["CHECKMK_VAR_SITE"])
        ),
        validate_certs=dict(
            type="bool",
            required=False,
            default=True,
            fallback=(env_fallback, ["CHECKMK_VAR_VALIDATE_CERTS"]),
        ),
        api_user=dict(
            type="str",
            required=False,
            aliases=["automation_user"],
            fallback=(env_fallback, ["CHECKMK_VAR_API_USER"]),
        ),
        api_secret=dict(
            type="str",
            required=False,
            no_log=True,
            aliases=["automation_secret"],
            fallback=(env_fallback, ["CHECKMK_VAR_API_SECRET"]),
        ),
        api_auth_type=dict(
            type="str",
            choices=["bearer", "basic", "cookie"],
            default="bearer",
            fallback=(env_fallback, ["CHECKMK_VAR_API_AUTH_TYPE"]),
        ),
        api_auth_cookie=dict(
            type="str",
            no_log=True,
            fallback=(env_fallback, ["CHECKMK_VAR_API_AUTH_COOKIE"]),
        ),
        client_cert=dict(
            type="path",
            required=False,
            default=None,
            fallback=(env_fallback, ["CHECKMK_VAR_CLIENT_CERT"]),
        ),
        client_key=dict(
            type="path",
            required=False,
            default=None,
            fallback=(env_fallback, ["CHECKMK_VAR_CLIENT_KEY"]),
        ),
    )


def base_api_url(params):
    """Build the REST API base URL from a module's params.

    Joining here rather than in every module keeps the trailing-slash handling
    in one place. A ``server_url`` ending in a slash would otherwise produce a
    doubled slash in front of the site name. The Checkmk API happens to accept
    that, but other consumers of the same variable are not as forgiving.

    Only trailing slashes are stripped, never a path prefix the user
    configured, so ``https://myserver/checkmk`` keeps its ``/checkmk``.

    ``server_url`` is required by ``base_argument_spec()``, but it is read
    defensively: an unset option reaches a module as ``None``, not as a missing
    key, and this must not raise before Ansible reports the missing option.
    """
    server_url = (params.get("server_url") or "").rstrip("/")

    return "%s/%s/check_mk/api/1.0" % (server_url, params.get("site"))


def normalize_folder(folder):
    """Normalize a Checkmk folder path to slash-format.

    Accepts regular paths ('/linux/production', 'linux/production/') and
    returns a '/linux/production' style path. The root folder is '/'.
    """
    folder = (folder or "").strip()
    if not folder.startswith("/"):
        folder = "/" + folder
    while "//" in folder:
        folder = folder.replace("//", "/")
    return folder.rstrip("/") or "/"


def merge_update_attributes(current, requested):
    """Return the full state for comparison and only the requested trees for PUT.

    Since Checkmk Werk #20077, unrelated credentials from GET lack the secrets
    required for PUT.
    """
    # SNMP credential types have different fields that must not be mixed.
    base = current.copy()
    for key in ("snmp_community", "management_snmp_community"):
        old = current.get(key)
        new = requested.get(key)
        if (
            isinstance(old, dict)
            and isinstance(new, dict)
            and "type" in new
            and new["type"] != old.get("type")
        ):
            del base[key]

    merged = dict_merge(base, requested)
    return merged, {key: merged[key] for key in requested}


def merge_results(results):
    """Merges two or more results. Call like this:
    over_all_result = merge_results({"created": create_result, "moved": move_result})"""

    return RESULT(
        http_code=list(results.values())[-1].http_code,
        msg=", ".join(
            ["%s (%d)" % (results[k].msg, results[k].http_code) for k in results.keys()]
        ),
        content=list(results.values())[-1].content,
        etag=list(results.values())[-1].etag,
        failed=any(r.failed for r in list(results.values())),
        changed=any(r.changed for r in list(results.values())),
    )


def remove_null_value_keys(params):
    """Takes the module.params and removes all parameters that are set to 'null'.
    This unsually removes all parameters that are neither explicitly set
    nor provided in the ansible task"""

    for k in list(params.keys()):
        if isinstance(params[k], dict):
            remove_null_value_keys(params[k])
        elif params[k] is None:
            del params[k]


def exit_module(
    module,
    result=None,
    http_code=0,
    msg="",
    content="{}",
    etag="",
    failed=False,
    changed=False,
    logger=None,
):
    if not result:
        result = RESULT(
            http_code=http_code,
            msg=msg,
            content=content,
            etag=etag,
            failed=failed,
            changed=changed,
        )

    result_as_dict = result._asdict()
    if logger:
        result_as_dict["debug"] = logger.get_log()
    module.exit_json(**result_as_dict)


GENERIC_HTTP_CODES = {
    200: (True, False, "OK: The operation was done successfully"),
    204: (True, False, "Operation done successfully. No further output."),
    400: (False, True, "Bad request: Parameter or validation failure"),
    401: (False, True, "The user is not authorized to do this request"),
    403: (False, True, "Forbidden: Configuration via Setup is disabled"),
    404: (False, True, "Not Found: The requested object has not been found"),
    405: (
        False,
        True,
        "This request is only allowed with other HTTP methods",
    ),
    406: (False, True, "The requests accept headers can not be satisfied"),
    412: (False, True, "If-Match header doesn't match the object's ETag"),
    415: (False, True, "The submitted content-type is not supported"),
    428: (False, True, "The required If-Match header is missing"),
    500: (False, True, "General Server Error"),
}

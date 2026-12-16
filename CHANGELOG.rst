=============================
checkmk.general Release Notes
=============================

.. contents:: Topics

v8.6.3
======

Release Summary
---------------

Support for Ubuntu 26 is here!

Minor Changes
-------------

- Agent role - Add support for Ubuntu 26.04 LTS.
- Agent role - Bump the default Checkmk version to 2.5.0p24
- Server role - Add support for Ubuntu 26.04 LTS.
- Server role - Bump the default Checkmk version to 2.5.0p24

v8.6.2
======

Release Summary
---------------

Bug fixes for the dcd and group modules.

Bugfixes
--------

- Host group, contact group and service group modules - Fix a failing task when ``groups`` is used with ``state=absent`` and none of the groups exist. The modules now report ``changed=false`` instead of returning no result.
- Roles - Bump default Checkmk version to 2.5.0p23.
- dcd module - Report unexpected errors as failed instead of as a successful task.

v8.6.1
======

v8.6.0
======

Minor Changes
-------------

- Agent role - Support delegated agent registration on Windows hosts. The registration target must be a Linux host with the Checkmk agent installed.
- All modules - ``http_code``, ``content`` and ``etag`` are now returned by every module that talks to the REST API. Existing return values are unchanged, the keys are only added.
- All modules - ``result_as_dict()`` was removed from ``module_utils.utils``. It returned a subset of the result and was what dropped the keys above. Every module exits through ``exit_module()`` now. This only affects code importing the helper directly from ``module_utils``, not playbooks or roles.

v8.5.1
======

Minor Changes
-------------

- Lower ``requires_ansible`` back to ``>=2.16.0`` to match the tested support. ansible-core 2.16 is the default on RHEL. Sanity tests cover every release from 2.16 to 2.21, integration and unit tests cover 2.16, 2.19, 2.20 and 2.21.

v8.5.0
======

Major Changes
-------------

- Downtime lookup - Add lookup plugin to fetch a single downtime.
- Downtime module - Add the option ``recurring`` (alias ``recur``) to set the recurring mode of a new downtime.
- Downtime module - Add the options ``downtime_id`` and ``site_id`` to select a single existing downtime by its ID.
- Downtime module - Add the options ``query`` and ``downtime_type`` to select downtimes by a Livestatus query. The query can be passed either as a JSON string or as a mapping.
- Downtime module - The module is now idempotent and can also update downtimes' end times.
- Downtime module - The option ``host_name`` is no longer required. Provide exactly one of ``downtime_id``, ``host_name`` and ``query``.
- Downtimes lookup - Add lookup plugin to get a list of downtimes.

Bugfixes
--------

- Site module - Fail with an actionable message when ``message_broker_port`` is missing while creating a connection on Checkmk 2.5.0 and newer, where the API requires it.
- Site module - Fix site connections without configuration replication being impossible to create on Checkmk 2.5.0 and newer, where the API requires the fields that Werk 16722 had made optional.
- rule module - Compare rule values structurally instead of rewriting parentheses to brackets, which silently ignored real changes to values containing parentheses or brackets inside strings.
- rule module - Do not issue a superfluous move API call when creating a rule with the default location.
- rule module - Do not modify the desired and current rule while normalizing them for comparison, so that the data sent to the API no longer depends on comparison side effects.
- rule module - Fail as documented when the provided ``rule_id`` does not exist, instead of reporting an unchanged success.
- rule module - Fix documentation examples that used a value format rejected by Checkmk 2.5, and document value format requirements, secret masking and rule location semantics.
- rule module - Translate ``host_labels`` and ``service_labels`` conditions to the label group format used by Checkmk 2.3 and newer, preventing a new rule from being created on every run when the old syntax is used.

Known Issues
------------

- Downtime module - On the Nagios core (Checkmk Community) a downtime cannot be modified in place, so the module deletes and re-creates it. The downtime is identical afterwards, but it gets a new ID.
- Downtime module - The option ``recurring`` only works on CMC-based editions. The module therefore ignores it on the Nagios core.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.downtime - Show a downtime identified by its ID
- checkmk.general.downtimes - Get a list of downtimes

v8.4.0
======

Release Summary
---------------

Quality-of-life improvements across all plugins.

Minor Changes
-------------

- All lookup modules - REST API errors now include the detail Checkmk reports about them, instead of only the generic message belonging to the HTTP status code. This makes validation failures diagnosable without inspecting the API by hand.
- All modules - The REST API base URL is now built by ``base_api_url()`` in ``module_utils/utils.py``, instead of ``CheckmkAPI`` and the four modules that do not use it each assembling it by hand. The trailing-slash handling therefore lives in one place on the module side too. This only affects code importing from ``module_utils``, not playbooks or roles.
- Lookup modules - Terms can now be passed as a single list, not only as separate arguments. Previously ``lookup('checkmk.general.host', my_host_list)`` failed with ``can only concatenate str (not "_AnsibleLazyTemplateList")``, and the Activation lookup module silently built an invalid URL instead.
- Lookup plugins, Inventory plugin - ``CheckMKLookupAPI`` gained a ``post()`` method alongside ``get()``, as groundwork for the monitoring collection endpoints, whose ``GET`` variants Checkmk 3.0 removes. None of the endpoints the lookup and inventory plugins currently use is a monitoring collection, so all of them keep using ``GET`` and nothing changes for playbooks or roles.
- Lookup plugins, Inventory plugin - ``CheckMKLookupAPI`` now encodes list valued query parameters as repeated keys, e.g. ``columns=name&columns=state``, which is the form the REST API expects. No plugin passes a list yet, so this only affects code importing the class directly from ``module_utils``, not playbooks or roles.
- Lookup plugins, Inventory plugin - ``CheckMKLookupAPI`` now takes ``server_url`` and ``site`` separately and joins them itself, instead of every caller building the site URL by hand. This only affects code importing the class directly from ``module_utils``, not playbooks or roles.

Bugfixes
--------

- All modules, lookup plugins and the inventory plugin - Normalize a trailing slash on ``server_url``. The documentation consistently showed the ``https://myserver/`` form, which built request URLs with a doubled slash in front of the site name. The Checkmk REST API tolerates that, but other consumers of the same variable do not.
- contact_group module - Fix idempotency and creation when "title" is omitted.
- host_group module - Fix idempotency and creation when "title" is omitted.
- service_group module - Fix idempotency and creation when "title" is omitted.

v8.3.0
======

Release Summary
---------------

Tag along for these features and fixes.

Minor Changes
-------------

- Add support in server role for optional parameter OMD create UID and GID
- Agent role - Add missing tags to several tasks and fix consistency issues.
- Agent role - Ten role variables are now declared in ``meta/argument_specs.yml`` and are therefore type checked when the role starts, which they were not before. Most values are converted automatically, but a value that cannot be converted now fails the run instead of being passed through unchecked. A non numeric entry in ``checkmk_agent_port`` for example now aborts the role.
- Server role - Add missing tags to several tasks and fix consistency issues.
- Server role - Ten role variables are now declared in ``meta/argument_specs.yml`` and are therefore type checked when the role starts, which they were not before. Most values are converted automatically, but a value that cannot be converted now fails the run instead of being passed through unchecked. A non numeric entry in ``checkmk_server_ports`` for example now aborts the role.

Bugfixes
--------

- Agent role - Raise ``min_ansible_version`` in ``meta/main.yml`` from ``2.4`` to ``2.18``, matching ``requires_ansible`` in ``meta/runtime.yml``. This is no functional change, just an alignment.
- Server role - Fix MKP management tasks failing when connecting as an unprivileged user without ACL support, by using ``su`` to switch to the site user instead of relying on ``become_user``.
- Server role - Raise ``min_ansible_version`` in ``meta/main.yml`` from ``2.4`` to ``2.18``, matching ``requires_ansible`` in ``meta/runtime.yml``. This is no functional change, just an alignment.

v8.2.0
======

Release Summary
---------------

Inventories and Chameleons.

Minor Changes
-------------

- Inventory plugin - Add ``domain_map`` option to append a domain suffix to hostnames based on host tags.
- Inventory plugin - Add ``exclude_tags`` option to exclude hosts with certain tags from the inventory.
- Inventory plugin - Add ``folder`` and ``recursive`` options to restrict the inventory to a Checkmk folder and optionally its subfolders.
- Inventory plugin - Add ``lowercase_hosts`` option to convert hostnames to lowercase.
- Server role - Add support for SLES 16.
- Server role - Switch web server handler from ``httpd` to ``Apache2`` for SLES 16.

v8.1.0
======

Release Summary
---------------

Quality of life and security improvements for the server role.

Minor Changes
-------------

- Remove the unused dependency on the ``ansible.utils`` collection.
- Server role - Apply the OMD site configuration before starting the site. Previously, a stopped site (e.g. freshly created or just updated) with ``omd_config`` defined was started first, only to be stopped again immediately to apply the configuration. Now the configuration is applied while the site is still stopped and the site is started only once.
- Server role - Use the site or package name as the loop label in the site and MKP management tasks for cleaner output. The ``no_log`` logic was also improved to be as little obstructive as possible.

Security Fixes
--------------

- Server role - The MKP management tasks no longer show the whole package dictionary, including a potentially configured ``download_password``, as the loop label. Additionally, the MKP download task now honors ``checkmk_server_no_log`` when a ``download_password`` is configured.

Bugfixes
--------

- Server role - Only update the site admin password when it actually differs from the configured one.

v8.0.0
======

Breaking Changes / Porting Guide
--------------------------------

- User module - The parameter ``auth_type`` no longer defaults to ``password``. Playbooks that create a new user and rely on this default must now set ``auth_type`` explicitly. Existing playbooks that already pass ``auth_type`` are unaffected.

Bugfixes
--------

- User module - Fix editing of users that authenticate via LDAP or SAML. Since 7.1.0, the parameter ``auth_type`` defaulted to ``password``, so every edit of an existing user silently reset LDAP- or SAML-authenticated users to local authentication. The default has been removed and the authentication option is now only changed when ``auth_type``, ``password`` or ``enforce_password_change`` is set explicitly.

v7.8.0
======

Minor Changes
-------------

- Discovery module - Add option to update service parameters for bulk discovery.
- Discovery module - Add support for Checkmk 3.0.

v7.7.0
======

Major Changes
-------------

- Role lookup - Add lookup plugin to fetch a single role's configuration.
- Role module - Add module to manage roles and permissions.
- Roles lookup - Add lookup plugin to list all configured roles.

Bugfixes
--------

- Role module - When creating a role with permissions, a failure while applying the permissions left the cloned role without adjusted permissions. The module now fails with ``changed=true`` and a message explaining that the role exists but the permissions have not been applied. Re-running the task with fixed permissions will fix this state.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.role - Get the configuration of a role
- checkmk.general.roles - Get a list of all roles

New Modules
-----------

- checkmk.general.role - Manage roles in Checkmk

v7.6.0
======

Minor Changes
-------------

- All modules - Cookie-based authentication can now be used without providing ``api_user`` and ``api_secret``. Bearer and basic authentication still require them.
- Checkmk inventory plugin - Credentials can now be provided via ``CHECKMK_VAR_*`` environment variables, ``checkmk_var_*`` Ansible variables, or the ``[checkmk_lookup]`` section in ``ansible.cfg``. Cookie-based authentication is also supported via the new ``api_auth_type`` and ``api_auth_cookie`` options.

Deprecated Features
-------------------

- Password module - The ``owner`` parameter was renamed to ``editable_by``. We keep ``owner`` as an alias, but the old name will be removed in a future release. Update your configuration to use ``editable_by``.

Bugfixes
--------

- Module utils - Fix basic authentication being broken due to an indentation error that left ``auth_str`` unassigned.
- Module utils - Fix version comparison to reliably handle patch release numbers greater than 10.
- Password module - Make the module compatible with Checkmk 3.0.0.

v7.5.0
======

Release Summary
---------------

Finalizing the new Checkmk edition names.

Minor Changes
-------------

- Both the agent and server role got some updated task titles. There are no functional changes, but the titles were aligned and improved for accessibility and readability.
- Finalize new edition naming in line with Checkmk 2.5. All modules and roles now support the new edition naming. Old names and identifiers continue to work but will now trigger a warning to start using the new names.

v7.4.0
======

Release Summary
---------------

Mother's Day is still two weeks out, but we care about parents nevertheless.

Minor Changes
-------------

- Agent role - Enable automatically adding the folder a host will be put in. This is disabled by default. With this feature enabled, the folder you want to put your host in will be created if it does not exist.
- Folder module - Enable creating folders including their parents. This enables creating complex folder structures without having to create every single folder on their own.

v7.3.2
======

Bugfixes
--------

- Agent role - Fix fallback download for commercial editions. It was discovered, that for a while the download of the appropriate agent package was broken in certain scenarios. This was due to a change in the Checkmk REST API, which needs a folder specified in order to download a generic agent. As this can fail in certain scenarios, the fallback now uses the vanilla agent.

v7.3.1
======

Release Summary
---------------

Spring cleaning: Polishing the documentation.

Minor Changes
-------------

- All modules - Rewrite environment variable authentication examples to use the task-level ``environment:`` block rather than inline ``lookup('ansible.builtin.env', ...)`` calls.
- All modules and lookup plugins - Add ``seealso:`` cross-references to related modules and plugins in ``DOCUMENTATION`` blocks.
- All modules and lookup plugins - Overhaul ``EXAMPLES`` blocks with clearer section structure, consistent quoting, realistic placeholder values, and expanded use-case coverage.

v7.3.0
======

Release Summary
---------------

Time to wake up for spring - The notification module is here!

Major Changes
-------------

- Notification module - Add module to manage notification rules.

Known Issues
------------

- Notification module - Before Checkmk 2.4.0p14, rule creation always creates new notification parameters.
- Notification module - Idempotency relies on the notification rule ID and falls back to the description. If none is provided, the module will fail.
- Notification module - The module is not tested against Checkmk 2.3 due to a shortcoming of the REST API. It should work, but configuration will be tedious, as all options need to be configured, not only relevant ones. We recommend upgrading your Checkmk.

New Modules
-----------

- checkmk.general.notification - Manage notification rules in Checkmk.

v7.2.3
======

Bugfixes
--------

- Agent role - Fix the minimal firewall management the agent role does. Due to a peculiarity in how the ``ufw`` module works, it was possible, that the firewall would become active, locking out users connected via SSH or disrupting other connections. Specifically the ``state`` attribute is removed from the specific task.

v7.2.2
======

Minor Changes
-------------

- Bakery module - Checkmk 2.5 uses UUIDs instead of simple integers for key IDs. While this change is backwards-compatible, the collection needs to support both formats. With this change, both integer and UUID key IDs can be used.
- Site module - Set default for ``configuration_connection.is_trusted`` to ``false``. This is also the default in Checkmk, but was not reflected in the collection yet. On rare occasion, this could cause failures. This is fixed now. Double-check your configuration and refer to the official user guide for details on the option.

Bugfixes
--------

- Agent role - Fix agent registration failure due to omitted activation of changes. In case a host was created by the agent role with a specific folder configured, activation of changes was skipped due the duplicate usage of a conditional variable. This is fixed now.
- LDAP module - Fix usage of ``mega_menu_icons`` and ``main_menu_icons`` for Checkmk 2.5.

v7.2.1
======

Release Summary
---------------

Adding lookup modules for activation processes. Yeah, I am disappointed in my creativity as well.

Major Changes
-------------

- Activation lookup modules - Add modules to lookup activation processes.

v7.1.0
======

Release Summary
---------------

Welcoming the chameleon to the family.

Major Changes
-------------

- Server role - Introduce initial support for Suse derivatives. Observe the "Known Issues", as this support is experimental!

Known Issues
------------

- Server role - SLES has dependencies, which cannot be managed by this role. Refer to the role README for details.
- Server role - Suse support does not yet cover the new version scheme starting with SLES 16. As soon as Checkmk supports SLES 16, we will look into updating the role accordingly.
- Server role - Suse support is currently tested only on openSUSE Leap 15. This means, that it is not tested on actual SLES. If you have any interest in this functionality and have a SLES 15 handy, we are happy to collaborate on this.

v7.0.1
======

Major Changes
-------------

- User module - The parameter ``auth_type`` now uses ``password`` as the default value. In most situations omitting the parameter was no problem at all, but it could fail in certain scenarios. Now the module will default to password authentication, if not defined otherwise.

Minor Changes
-------------

- User module - Checkmk 2.5.0 renames the ``mega_menu_icons`` parameter of the user management REST API endpoints. The new name ``main_menu_icons`` will be used by the user module for Checkmk 2.5.0, while the old name is used for earlier versions of Checkmk. The old name remains as an alias in Checkmk 2.5.0, so that it should still work with older versions of this collection for now.

v7.0.0
======

Release Summary
---------------

Breaking in the new year with a breaking change.

Breaking Changes / Porting Guide
--------------------------------

- Lookup modules - Remove obsolete ``ANSIBLE_LOOKUP_`` environment variables and ``ansible_lookup_`` ansible variables. These were marked as obsolete already in ``5.11.0``. If you used this naming, use the new ``checkmk_var_`` naming instead, as the obsolete variable pattern is discouraged by the Ansible project.
- Rename authentication variables ``automation_user`` to ``api_user`` and ``automation_secret`` to ``api_secret``. This includes the internal variables ``checkmk_var_automation_user`` and ``checkmk_var_automation_secret`` as well. In all instances, ``automation_`` was renamed to ``api_``. Update your configuration accordingly. The old names ``automation_user`` and ``automation_secret`` are retained as aliases for a while. This is a temporary measure and is only supposed to ease the migration. Do not rely on these aliases!

v6.7.0
======

Release Summary
---------------

Introducing support for mTLS.

Minor Changes
-------------

- All modules - Enable mTLS support for all modules. This is not a Checkmk feature, but one of Ansible and the respective web server. This collection only provides the means to use mTLS, we neither document how to implement it, nor will we provide support on top of enabling the basic functionality.

v6.6.1
======

Release Summary
---------------

New years cleaning.

Minor Changes
-------------

- Bump some build-related dependencies and improve testing logic.
- Clean up some module meta data, playbooks and inventory.
- Server role - Minor change to the compatibility message, in case an OS is not supported.

v6.6.0
======

Release Summary
---------------

Happy Holidays!

Major Changes
-------------

- LDAP Connection lookup module - Add module to look up details of a single LDAP connection.
- LDAP Connections lookup module - Add module to look up all LDAP connections and their details.
- LDAP module - Add module for LDAP connections. Refer to the module documentation for further details.

Minor Changes
-------------

- All roles and modules - Switch from deprecated ``ansible_*``-style variables to ``ansible_facts[foo]``- style. This should have no functional implications, it merely follows Ansible best practice.
- Thanks to our very own knowledge team (the folks in charge of https://docs.checkmk.com), all READMEs and adjacent files have been reviewed and improved wherever necessary.

v6.5.0
======

Release Summary
---------------

The aux_tag module is here!

Minor Changes
-------------

- Bump minimum `ansible-core` version to `2.18`, as that is the oldest version we test against. Chances are, that older versions of `ansible-core` still work, but we do not verify that. So you could manually change `meta/runtime.yml` to circumvent this limitation, but we do recommend using up-to-date `ansible-core` versions.
- Bump project `ansible-core` to `2.20`. This is used for development and testing. We do recommend to use the latest stable `ansible-core` version, but that is up to you. The only limit we impose, is the minimum version in `meta/runtime.yml` but that can be circumvented as well.
- aux_tag module - Add new module to manage auxiliary tags in Checkmk. Auxiliary tags can be created, updated, and deleted independently, making it easier to manage tag hierarchies and dependencies.

Bugfixes
--------

- Site module - Fix the management of connections without configuration replication.

New Modules
-----------

- checkmk.general.aux_tag - Manage auxiliary tags in Checkmk.

v6.4.1
======

Minor Changes
-------------

- Server role - Fix support for Oracle Linux.

v6.4.0
======

Release Summary
---------------

Update Operating System support for ``agent`` and ``server`` role: Debian 13 and RedHat 10 are here!

Minor Changes
-------------

- Agent role - Add support for Debian 13 and RedHat 10.
- Server role - Add support for Debian 13 and RedHat 10. Server setups are available from Checkmk 2.4.0p16 onwards.
- Server role - Add support for delegation of downloading the Checkmk Server Setup and GPG Key.

Bugfixes
--------

- Agent role - Replace misplaced ``checkmk_server_version`` variable with correct ``checkmk_agent_version``.

v6.3.1
======

Release Summary
---------------

Bugfix release.

Bugfixes
--------

- All roles - Update edition name mapping to compensate future naming changes.
- Downtime module - Bug fix documentation example, where the time stamps were not quoted correctly.
- Inventory plugin - Update CheckMKLookupAPI arguments in Inventory.

v6.3.0
======

Release Summary
---------------

Introducing the long-awaited module for dynamic host management (also known as the DCD)!

Major Changes
-------------

- DCD module - Add DCD module. Thanks to Atruvia AG (https://atruvia.de/) for donating the initial code!

Minor Changes
-------------

- Authentication - Thanks to Atruvia AG (https://atruvia.de/), all modules now support two more modes of authentication. In addition to ``bearer``, you can now use both ``basic`` and ``cookie`` authentication. Refer to the respective module documentation for details.
- Idempotency - Differences in the desired and current state are currently computed in each module separately. Thanks to Atruvia AG (https://atruvia.de/) there now is a ``ConfigDiffer`` class, which can be used for this moving forward.
- Server role - Add support for optional use of a HTTP proxy for downloading the Checkmk Server Setup and GPG Key.

Bugfixes
--------

- Site module - Fix idempotency.

New Modules
-----------

- checkmk.general.dcd - Manage Dynamic Host Management.

v6.2.3
======

Release Summary
---------------

Housekeeping.

Minor Changes
-------------

- Bump minimum `ansible-core` version to `2.17`, as that is the oldest version we test against. Chances are, that older versions of `ansible-core` still work, but we do not verify that. So you could manually change `meta/runtime.yml` to circumvent this limitation, but we do recommend using up-to-date `ansible-core` versions.
- Bump project `ansible-core` to `2.19`. This is used for development and testing. We do recommend to use the latest stable `ansible-core` version, but that is up to you. The only limit we impose, is the minimum version in `meta/runtime.yml` but that can be circumvented as well.

Bugfixes
--------

- Make implicit boolean conversion in filters explicit. This should have no functional impact but makes for a clear format.
- Quoted truthy values are now proper truthy values. This should have no functional impact but makes for a clear format.
- Rule module - The rule module supports a check mode, but the corresponding flag was set to 'false'. This is fixed now.

v6.2.2
======

Release Summary
---------------

Bugfix release.

Minor Changes
-------------

- The collection dependencies were updated. The `ansible.windows` collection was missing and for the existing collections the minimum version was raised. This should not have any effect for users, as the constraints are still rather wide.

Bugfixes
--------

- Server role - Document permission issues for MKP management, when using an unprivileged user to connect to remote host. See the role README for more details.
- Server role - Fix edition handling for site updates.

v6.2.1
======

Bugfixes
--------

- Password module - Ensure GET and DELETE requests are sent without an HTTP body.
- Rule module - The `rule` module used a function called `safe_eval` from the Ansible utils, which provided a safer `eval` function especially for older Python versions. The function is deprecated, as in recent Python versions (all currently supported), there is `literal_eval`, which has the same security features. This function is used now.
- Server role - Checkmk edition handling was inconsistent in the site management playbooks. This is fixed now, but in case you have not used the `edition:` key per site as suggested in `defaults/main.yml`, you need to add it now.
- Timeperiod module - Ensure GET and DELETE requests are sent without an HTTP body.
- tag_group module - Ensure GET and DELETE requests are sent without an HTTP body.

v6.2.0
======

Minor Changes
-------------

- Agent role - Re-align Windows with Linux file management. The two playbooks had diverted in the past and are now re-aligned again.
- Roles - Clean up setup files after successfull role execution.

Bugfixes
--------

- Server role - Fix permissions on MKP files after transfer or download.

v6.1.0
======

Minor Changes
-------------

- All modules - Change API call timeout to 60 seconds and retry to 1 to avoid server overload. This is a temporary measure, as currently repeating the same expensive query on an already overloaded server several times does actually worsen the situation. As soon as this is fixed upstream, we will re-establish the original back-off mechanism.

Bugfixes
--------

- Agent role - The agent role now properly moves hosts based on the ``checkmk_agent_folder`` variable. Before, there were two possible behaviors. Either the host was in the expected folder and its atrributes were updated if set. Or the agent role would fail, if the host was in a different folder than defined in ``checkmk_agent_folder`` and had attributes set. While the new behavior now actually is idempotent, it might be surprising, that hosts would be moved in the folder structure, if the ``checkmk_agent_folder`` variable does not match the current folder of the host. So while this is a bug fix by definition, please take note and check your configuration!

v6.0.1
======

Release Summary
---------------

Build related changes and minor useability improvements.

Minor Changes
-------------

- Build - Move development stack entirely from Docker to Podman. This has no imapact on collection users, but on developers.
- Playbooks - Add new use-case playbook, that shows how to derive environment variables from ini-style variables.
- Roles - Restructure role default variables to improve accessibility.

v6.0.0
======

Release Summary
---------------

Remove sub-par firewall management.

Major Changes
-------------

- Server role - Harmonize firewall management accross distributions and simplify configuration. Refer to the README for details! If you need elaborate firewall management, use a dedicated role!

Breaking Changes / Porting Guide
--------------------------------

- Agent role - Remove advanced firewall configuration options and revert to basic firewall management. If you used the `checkmk_agent_server_ips` or `checkmk_agent_configure_firewall_zone` option, you need to take action. Refer to the README for details. If you need elaborate firewall management, use a dedicated role!

v5.11.0
=======

Major Changes
-------------

- All lookup modules - Add new environment and inventory variables, which follow the naming schemes `CHECKMK_VAR_` and `checkmk_var_` respectively. The existing variables can still be used, but are deprecated and will be removed with a later release. Refer to the module documentation for details.
- All normal modules - Add new environment variables, which follow the naming scheme `CHECKMK_VAR_`. The existing variables can still be used, but are deprecated and will be removed with a later release. Refer to the module documentation for details.

Minor Changes
-------------

- server role - Add Checkmk version in the filename of site backup.
- server role - Add support for optional GPG credentials in the download process.

Bugfixes
--------

- Server role - Fix the server role tags. Some existing tags are added to additional existing tasks, in order to make the run of certain tasks working when executing playbook with tags.

v5.10.1
=======

Release Summary
---------------

Some more house keeping and a minor security fix.

Bugfixes
--------

- Server role - Fix accidental password logging in Ansible output, even if `no_log` was enabled.

v5.10.0
=======

Release Summary
---------------

Code cleaning and inventory organizing.

Minor Changes
-------------

- Agent role - Use the generic `ansible.builtin.package` module for all packaging related tasks.
- All modules - Move basic module parameters to utils. No functional changes.
- Dynamic Inventory Source - Add possibility to update ansible_host with ip address from Checkmk
- Server role - Use the generic `ansible.builtin.package` module for all packaging related tasks.

Bugfixes
--------

- Server role - The MKP management expects a boolean value for __mkp.installed and __mkp.enabled but in README.md and defaults.yml the usage examples set them as string. Changed README.md but also added "| bool" to force boolean even if string is defined.
- Server role - The MKP management failed when try to install a MKP package that already exists in the server. Added a conditional to validate stderr and don't fail if "exists on the site" is found.
- Server role - The MKP management was using 'omd su site -c' to execute commands as site user but it does not work in all flavors/versions so changed to become_user instead.

v5.9.0
======

Release Summary
---------------

Spring cleaning. Some module maintenance and some quality of life improvements for developing the collection.

Minor Changes
-------------

- Development - Many clean-ups and fixes in various places. No functional changes.
- Development - The main Vagrant box which supports development of this collection was moved to Debian 10, Podman and uv. This change does not affect the contents of the collection. It should also be mostly transparent for contributors, developing content for the collection. But be advised, if something feels off, these changes might be relevant.
- Discovery module - Support the latest development version of Checkmk. This is a work in progress, but should enable using the collection with daily builds of Checkmk.
- tag_group module - Add "aux_tags" suboption for tags in tag_group module.

Known Issues
------------

- tag_group module - The "aux_tags" suboption introduced in this version enables assigning existing "aux_tags" to tag groups. It does not enable management of "aux_tags" themselves. See issue 771 for progress on that module.

v5.8.0
======

Release Summary
---------------

Checkmk 2.4.0 support is here!

Major Changes
-------------

- All modules and roles - Supporting Checkmk 2.4.0 from this version onwards.
- Discovery module - Rewrite the whole module for better support across Checkmk versions.

Minor Changes
-------------

- All modules - Enable extended logging.
- Server role - Make GPG key download URL configurable.
- Site module - Support the new mandatory broker port parameter.

Bugfixes
--------

- User role - No longer allow to modify the user that is used for API authorization.

v5.7.0
======

Release Summary
---------------

Agent Smith approved.

Minor Changes
-------------

- Agent role - Enable specifying a custom timeout for downloading the agent setup from the server.

Bugfixes
--------

- Agent role - Fix quoting of passwords for agent registration.

v5.6.0
======

Release Summary
---------------

Enable MKP management for the server role.

Minor Changes
-------------

- Server role - Enable management of MKP packages.

v5.5.0
======

Release Summary
---------------

Make the server tmp directory configurable.

Minor Changes
-------------

- Server role - Make tmp directory configurable.

Bugfixes
--------

- Agent role - Fix permissions on vanilla agent setup file.
- Server role - Fix argument spec for checkmk_server_sites.edition.

v5.4.0
======

Release Summary
---------------

Enabling proxy registration for the agent role.

Minor Changes
-------------

- Agent role - Add option to perform a proxy registration. Refer to the README for details.

v5.3.2
======

Release Summary
---------------

Build related changes and documentation fixes for the holiday season.

v5.3.1
======

Bugfixes
--------

- contact_group module - Fix the passing of the 'customer' attribute, when the 'groups' parameter is used.
- host_group module - Fix the passing of the 'customer' attribute, when the 'groups' parameter is used.
- rule module - Fix moving of existing rules to a different folder.
- service_group module - Fix the passing of the 'customer' attribute, when the 'groups' parameter is used.

v5.3.0
======

Major Changes
-------------

- Dynamic Inventory Source - Add dynamic inventory source for Checkmk.
- Site lookup module - Add module to lookup details of a single site.
- Site module - Add module for distributed monitoring. Refer to the module documentation for further details.
- Sites lookup module - Add module to lookup all sites and their details in a distributed monitoring setup.

Minor Changes
-------------

- Rule module - Return 'content' and 'http_code', which includes the 'rule_id'.

Bugfixes
--------

- Folder module - Fix an issue, where the folder module would create an uppercase folder but would not be able to find said folder.

Known Issues
------------

- Site module - To completely enable a site, the livestatus certificate needs to be trusted. This cannot be done with the site module. As of now, there is no automatic way to do this, so you need to log into the site and add the certificate to the trusted certificates manually.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.site - Show the configuration of a site
- checkmk.general.sites - Get a list of all sites

New Modules
-----------

- checkmk.general.site - Manage distributed monitoring in Checkmk.

v5.2.1
======

Release Summary
---------------

Bugfix Release.

Bugfixes
--------

- Folder module - Fix bug, where `update_attributes` failed on a folder with the Network Scan enabled.

v5.2.0
======

Release Summary
---------------

Some bug fixing and a module update.

Minor Changes
-------------

- Agent role - Allow registration on mixed protocol environments. This means the central and remote site do not both have to use either HTTP or HTTPS.
- Tag_group module - Enable module for Checkmk 2.4.0 by using `id` instead of `ident` to identify tag groups and their tags. See https://checkmk.com/werk/16364 for background information.
- Tag_group module - Migrate module to new collection API.
- The local development environment was cleaned up. We removed all traces of VirtualBox and now exclusively use KVM/QEMU virtualization. This has no effect on using the collection. It only affects you, if you develop for this collection and used the `Vagrantfile` or `Makefile`.

Bugfixes
--------

- Agent role - Fix registration in cases where a prior registration failed.
- Downtime module - Downtimes are now correctly removed when only specifying a single service.

v5.1.0
======

Release Summary
---------------

Some love for the agent role.

Minor Changes
-------------

- Agent role - All internal variables are now prefixed with a double underscore (`__`). If you hooked into any variable, which is not in `defaults/main.yml` you need to check your inventory. Be advised, that it is bad practice, to use internal variables directly.
- Agent role - Improve idempotency by reading the registration states both for Agent registration and Updater registration and skipping the registration if it is not necessary.
- Server role - All internal variables are now prefixed with a double underscore (`__`). If you hooked into any variable, which is not in `defaults/main.yml` you need to check your inventory. Be advised, that it is bad practice, to use internal variables directly.
- Testing - Testing against Python 3.8 was removed for all modules.

Bugfixes
--------

- Agent role - For Windows hosts the download of correct setup files was broken due to a mixup in the modules used to fetch the files. The role would always fall back to the GENERIC agent, even if a specific agent was available. This is fixed now.

v5.0.0
======

Release Summary
---------------

(Re)writing history with overhauled modules and updated Checkmk, Ansible, Distribution and Python support.

Major Changes
-------------

- Discovery module - The module now fully supports Checkmk 2.3.0. Additionally, two new parameters were introduced, `update_service_labels` and `monitor_undecided_services`. Refer to the module documentation for further details.
- Rule module - The complete module was rewritten to use the new module API. Additionally, a parameter "rule_id" was introduced to modify existing rules. Refer to the module documentation for further details.

Minor Changes
-------------

- Agent role - Add support to open firewall for a list of IPs.
- Agent role - Replace `ansible.builtin.yum` with the succeeding `ansible.builtin.dnf`.
- Server role - Replace `ansible.builtin.yum` with the succeeding `ansible.builtin.dnf`.
- Several modules - Remove unnecessary HTTP codes which get already imported via utils.py.
- Testing - Add Ansible 2.17 to all tests. Be advised, that this Ansible release drops support for Python 2.7 and 3.6.
- Testing - Add Ubuntu 24.04 to the Molecule tests.
- Testing - All tests now cover Checkmk 2.3.0.
- Testing - Remove Ansible 2.14 from all tests, as it is EOL.
- Testing - Remove Checkmk 2.0.0 from all tests, as it is EOL.
- Testing - The Molecule tests now run on Ubuntu 22.04.

Breaking Changes / Porting Guide
--------------------------------

- Agent role - Not really a breaking change, but we removed the internal variable `checkmk_agent_server_ip`. If you set this variable in your inventory, please make sure to update your configuration accordingly!
- Folder lookup module - Return the complete folder information, not only the extensions. To keep the current behavior in your playbooks, you want to use `{{ my_lookup_result.extensions }}` instead of `{{ my_lookup_result }}`.

v4.4.1
======

Release Summary
---------------

Bugfix Release.

Minor Changes
-------------

- Add 'ansible.utils' collection as an explicitely dependency. We already had this dependency, but are now declaring it explicitely.

Bugfixes
--------

- Host module - Fix hosts always being created in the main directory.

v4.4.0
======

Release Summary
---------------

Spring is here! With a rewritten host module including check mode and cluster support.

Major Changes
-------------

- Host module - Add support for cluster hosts.
- Host module - Enable check mode.
- Host module - Update attribute management behavior. Refer to the documentation for details.

Minor Changes
-------------

- Host module - Migrate module to the new collection API.

Bugfixes
--------

- Bakery module - Fix failing integration test due to wrong key passphrase.
- Folder module - Fix issue where the `name` (alias `title`) was entirely ignored.
- Folder module - Fix issues with uppercase and lowercase names.

v4.3.1
======

Release Summary
---------------

Bugfix Release.

Bugfixes
--------

- Rule module - Fix empty rule conditions.

v4.3.0
======

Release Summary
---------------

Reworking the CI, enhancing code quality and improving modules.

Minor Changes
-------------

- Folder module - Extend attribute management. Please refer to the module documentation for more details.
- Lookup modules - Enable usage of ini files, environment and inventory variables to configure basic settings for the lookup plugins, like e.g., the server_url or site alongside the authentication options. Refer to the module documentation for details.
- Rule module - Introduce rule_id to uniquely identify rules. This ID can be retrieved e.g., using the lookup plugin. Refer to the module documentation for further details.

Bugfixes
--------

- Folder module - Fix idempotency when using "attributes" parameter for creating a folder.
- Folder module - Parents will be parsed properly now. This means, that parents given as a string will now be parsed as a list of one.
- Host module - Parents will be parsed properly now. This means, that parents given as a string will now be parsed as a list of one.
- User module - Fix bug, where an absent user was created, if 'reset_password' was used.

Known Issues
------------

- Lookup modules - When using inventory variables to configure e.g., the server_url, it is not possible to assign other variables to these variables. This is a limitation of Ansible itself.

v4.2.0
======

Release Summary
---------------

Happy New Year!

Major Changes
-------------

- Tag_group module - Rewrite module and migrate to new collection API.
- User module - Rewrite module and migrate to new collection API.

Minor Changes
-------------

- Server role - Improve role speed by skipping downloads.
- Tag_group module - Enable `help` and `repair` options.
- User module - Enable several interface options.

Bugfixes
--------

- Agent role - Fix `become` in handler, which could cause errors on delegation.
- Rule module - Fix idempotency for rule location relative to another rule_id, by getting the target folder from neighbour rule.

v4.1.0
======

Release Summary
---------------

Happy holidays, everyone!

Major Changes
-------------

- Rule lookup plugin - Show a particular rule.
- Rules lookup plugin - List the rules of a ruleset.
- Ruleset lookup plugin - Show a particular ruleset.
- Rulesets lookup plugin - Search rulesets.

Minor Changes
-------------

- Password module - Improve error handling.

Bugfixes
--------

- Password module - Fix non-required module options being wrongly required.

v4.0.1
======

v4.0.0
======

Release Summary
---------------

Move fast, break things.

Major Changes
-------------

- Bakery lookup plugin - Get the status of the Checkmk Agent Bakery.

Minor Changes
-------------

- Activation module - Implement proper support for `redirect` parameter. This means, the activation module can now optionally wait for a completed activation or just trigger it and move on.
- Discovery module - Print error message, when using state "tabula_rasa" in bulk discovery mode, because that state is not supported by the API.
- Lookup API - Add improved error handling.

Breaking Changes / Porting Guide
--------------------------------

- Agent role - We restructured the agent. That entails a lot of changes, and we tried to keep everything stable. However, we cannot guarantee stability as we do not know all use-cases out there. Hence this change is also considered breaking.
- Server role - It became necessary to make the way states are handled more consistent. The most siginificant change is, that all sites not in state "started" will be stopped. For all other states please consult the role's README.
- Variable names - We aligned the names of variables throughout the collection. This can impact your existing configuration. Please review the variable names and apapt your configuration accordingly. For more details see `CONTRIBUTING.md`.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.bakery - Get the bakery status of a Checkmk server

v3.4.0
======

Release Summary
---------------

Supporting managed service providers, admins and security. All in one release.

Minor Changes
-------------

- Agent role - Avoid logging passwords by default for extra security
- Agent role - Introduce variable to configure agent mode. Refer to the README.
- Contact group module - Add support for the Checkmk Managed Edition (CME).
- Host group module - Add support for the Checkmk Managed Edition (CME).
- Password module - Add support for the Checkmk Managed Edition (CME).
- Server role - Add new states "enabled" and "disabled" for site management.
- Server role - Avoid logging passwords by default for extra security
- Server role - Enable configuration of omd config values. Refer to the README for details.
- Service group module - Add support for the Checkmk Managed Edition (CME).
- User module - Add support for the Checkmk Managed Edition (CME).

Bugfixes
--------

- Agent role - Fix agent port check for agent modes other than "pull".

v3.3.0
======

Release Summary
---------------

This is the librarian release: We added some lookups.

Major Changes
-------------

- Folder lookup plugin - Look up the configuration of a folder.
- Folders lookup plugin - Look up all folders.
- Host lookup plugin - Look up the configuration of a host.
- Hosts lookup plugin - Look up all hosts.
- Timeperiod module - Add timeperiod module.

Minor Changes
-------------

- Agent role - Add support for firewall configuration on Debian derivates.
- Discovery module - Use the version comparison utils.
- Server role - Site management can now be done without specifying 'admin_pw'.
- Utils - Provide a class CheckmkVersion to simplify version comparison.

Bugfixes
--------

- Agent role - Performing the agent registration on a remote would fail, if the host was just created. This release introduces a workaround to enable this.
- Folder module - When creating a new folder with "attributes" parameter, the attributes were ignored. This is now fixed.

Known Issues
------------

- Server role - Not having to provide an admin password introduces a problem though, as users could create sites without knowing the randomly generated password. A task is introduced to mitigate this, but the solution there could be improved.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.folder - Get folder attributes
- checkmk.general.folders - Get various information about a folder
- checkmk.general.host - Get host attributes
- checkmk.general.hosts - Get various information about a host

New Modules
-----------

- checkmk.general.timeperiod - Manage time periods in checkmk.

v3.2.0
======

Minor Changes
-------------

- Agent role - Add preflight check for correct Checkmk edition.
- Agent role - Allow the role to download folder-specific agents.
- Server role - Add preflight check for correct Checkmk edition.

Bugfixes
--------

- Agent role - Fix activation handler URL.
- Agent role - Fix agent and update registration on remote sites.

v3.1.0
======

Release Summary
---------------

It is summer and you want to look outside, so we added Windows.

Major Changes
-------------

- Agent role - Add support for Windows.
- Version lookup plugin - Add Version lookup plugin.

Minor Changes
-------------

- Discovery module - Add handling for 409 response.

New Plugins
-----------

Lookup
~~~~~~

- checkmk.general.version - Get the version of a Checkmk server

v3.0.0
======

Release Summary
---------------

Removing deprecated module options and more cleaning.

Minor Changes
-------------

- Agent role - Allow throttling of discovery task to limit load on Checkmk server.
- Folder module - Warn about mutually exclusive attribute options on older Checkmk versions and fail on recent Checkmk versions. See 'Breaking Changes'.

Breaking Changes / Porting Guide
--------------------------------

- Folder module - The module options 'attributes', 'update_attributes' and 'remove_attributes' are now mutually exclusive. Using more than one on a single task will cause a warning or error.
- Host group module - Deprecated options 'host_group_name' and 'host_groups' were removed. Use 'name' and 'groups' instead!
- Host module - Deprecated option 'host_name' was removed. Use 'name' instead!
- Rule module - Deprecated option 'folder' was removed. Use 'location' instead!

v2.4.1
======

Minor Changes
-------------

- Agent role - The activate changes handler was missing the server port. This is fixed now.

v2.4.0
======

Release Summary
---------------

Enabling more operating systems!

Minor Changes
-------------

- Agent role - Ensure fresh data before adding services to host.
- Agent role - Ensure support for Debian 12.
- Discovery module - Improve resilience and stability.
- Server role - Add feature to clean up unused Checkmk versions on the server.
- Server role - Enable explicit support for Oracle Linux 8.
- Server role - Ensure explicit support for Debian 12.

Known Issues
------------

- Discovery module - The module does not work on a controller host with Python 2.

v2.3.0
======

Release Summary
---------------

Features all over the place!

Major Changes
-------------

- Discovery module - Add support for bulk discoveries.
- Password module - Add password module.

Minor Changes
-------------

- Server role - Add support for RHEL and CentOS 9
- Utils - Introduce retries for API calls in case of timeouts.

New Modules
-----------

- checkmk.general.password - Manage passwords in checkmk.

v2.2.0
======

Release Summary
---------------

Extend OS support in roles and fix some minor issues in modules.

Minor Changes
-------------

- Activation module - Properly add If-Match header.
- Agent role - Add support for AlmaLinux and Rocky Linux, both versions 8 and 9.
- Agent role - Bump default Checkmk version to 2.2.0.
- Module utils - Remove workaround from version 2.1.0, where all modules were passed the If-Match header.
- Server role - Add support for AlmaLinux and Rocky Linux, both versions 8 and 9.
- Server role - Bump default Checkmk version to 2.2.0.

Bugfixes
--------

- Downtime module - The comment has a default value now

v2.1.0
======

Major Changes
-------------

- Bakery module - Migrated to use module_utils.
- Discovery module - Migrated to use module_utils.
- contact_group module - The module was not compatible with Checkmk 2.2. This is fixed now.
- host_group module - The module was not compatible with Checkmk 2.2. This is fixed now.
- service_group module - The module was not compatible with Checkmk 2.2. This is fixed now.

Bugfixes
--------

- Discovery module - Properly handle redirects to wait for completion of background jobs.
- Downtime module - The module handles timezones properly now.
- Integration tests - A bug was fixed, where the integration tests did not use the correct Checkmk version.
- Utils - With Checkmk 2.2.0p3 the activation introduces a breaking change, which we need to handle. As a workaround we added the 'If-Match' header to all API requests.

Known Issues
------------

- Utils - All API calls send the 'If-Match' header. This is a workaround and will be fixed in a future release.

v2.0.0
======

Release Summary
---------------

Welcome to the new world!

Breaking Changes / Porting Guide
--------------------------------

- The renaming of the collection has concluded. If you are reading this, you on the right release and repository and should be able to use the collection just as you are used to. Make sure to double check, that you are using the new FQCNs!

v1.0.0
======

Release Summary
---------------

This collection was renamed to checkmk.general. Please use the new name moving forward!

Breaking Changes / Porting Guide
--------------------------------

- This collection was renamed and module redirects have been activated. That means, if you are using this release, you also need the new collection to be installed. Otherwise things will break for you. In any way you should now move to the new collection name: checkmk.general.

v0.23.0
=======

Major Changes
-------------

- folder module - Add support for 'update_attributes' and 'remove_attributes'. Read the documentation for further details.

Minor Changes
-------------

- folder module - Add support for check mode.
- tag_group module - Code cleanup. Should have no effect on functionality, but mentioning it here for transparency.

v0.22.0
=======

Release Summary
---------------

Further centralizing.

Major Changes
-------------

- module_utils - Extend centralization by providing types and further utils.

Minor Changes
-------------

- Playbooks - Reorganize and clean up playbooks. This is a constant work in progress.

v0.21.0
=======

Major Changes
-------------

- Add Bakery module

Minor Changes
-------------

- Server role - Added support for almalinux

Bugfixes
--------

- Agent role - Fix activate changes handler failing with self-signed certificate

New Modules
-----------

- checkmk.general.bakery - Trigger baking and signing in the agent bakery.

v0.20.0
=======

Minor Changes
-------------

- Agent role - Make firewall zone configurable on RedHat derivates.
- Host module - Enable update and removal of attributes in addition to fully managing them. This is analogous to the Checkmk REST API. Additionally the "folder" attribute has no default value anymore except on creation.

Bugfixes
--------

- Rule module - Fix crash, if the Checkmk REST API does not return a value for the "disabled" property.

v0.19.0
=======

Release Summary
---------------

Centralizing functions.

Major Changes
-------------

- We dropped support for Ansible 2.11 and Python 2 entirely. That means you can still use this collection with older versions, we just do not test against them anymore.
- module_utils - Introduce a centralized library to call the Checkmk API.

Minor Changes
-------------

- We added support for Ansible 2.14.

Bugfixes
--------

- User module - Fix creation of automation users.

v0.18.0
=======

Major Changes
-------------

- Add user module.
- Rule module - Enable check mode.

Bugfixes
--------

- Agent role - Fix support for CCE.

Known Issues
------------

- User module - Currently no automation users can be created due to a mismatch of 'auth_type'
- User module - The parameter "interface_options" is not yet usable

New Modules
-----------

- checkmk.general.user - Manage users in Checkmk.

v0.17.1
=======

Minor Changes
-------------

- Agent role - Add cloud edition support.

v0.17.0
=======

Release Summary
---------------

Collected bugfixes.

Minor Changes
-------------

- Agent role - Make forcing of foreign changes on activation by handler configurable.
- Rule module - Improve rule comparison logic. No dummy rule is necessary for comparison anymore.
- contact_group module - Fix Ansible Galaxy linting findings.
- discovery module - Fix Ansible Galaxy linting findings.
- downtime module - Fix Ansible Galaxy linting findings.
- host_group module - Fix Ansible Galaxy linting findings.
- rule module - Fix Ansible Galaxy linting findings.
- service_group module - Fix Ansible Galaxy linting findings.

Bugfixes
--------

- Agent role - Fix delegation of activation in handler.

v0.16.2
=======

Release Summary
---------------

Bugfix Release.

Bugfixes
--------

- Agent role - Add explicit "become: false" to the "Discover services and labels on host." task.
- Downtime module - Fix handling of parameters start_after and end_after.

v0.16.1
=======

Bugfixes
--------

- Agent role - Fix erroneous usage of "checkmk_agent_pass" in activation handler.

v0.16.0
=======

Minor Changes
-------------

- Agent role - Enable automatic activation of changes when needed for this role. Refer to the README for details.
- Agent role - Enable registration for TLS and agent updates on remote sites.
- Agent role - RedHat - Only try to configure firewalld, if the systemd service is present.
- Playbooks - Add use case playbook for registering agents on remote sites.
- Rule module - Now its possible to choose a position when creating a rule. The ID of the created rule is returned in the task's response.

Bugfixes
--------

- Rule module - Now properly comparing the specified rule with the existing ones to achieve idempotency.

Known Issues
------------

- Rule module - comparing the specified rule with the existing ones leads to additional changes in CMK's audit log

v0.15.0
=======

Major Changes
-------------

- The folder module now uses `name` instead of `title`. The latter is retained as an alias until further notice.
- The host module now uses `name` instead of `host_name`. The latter is retained as an alias but will be removed with a future release.

Minor Changes
-------------

- Agent role - Respect the variable `checkmk_agent_host_name` when downloading host specific agents.
- The playbooks shipped with the collection were cleaned up and update. Just for awareness.

Breaking Changes / Porting Guide
--------------------------------

- Agent role - Remove host attribute `tag_agent` from the defaults. Should not be a breaking change, but be aware of it.

v0.14.0
=======

Deprecated Features
-------------------

- host_group module - The module was released with the module options `host_group_name` and `host_groups`. These have ben renamed to `name` and `groups` to align with our standards. The old names will be removed in a future release.

v0.13.0
=======

Major Changes
-------------

- Add service_group module.

Minor Changes
-------------

v0.12.0
=======

Major Changes
-------------

- Add contact_group module.

Minor Changes
-------------

- Agent role - Add option to download agent setup to control node and then upload to target.
- Downtime module - Improve readability of messages in case of API errors.

Bugfixes
--------

- Agent role - Fix timeouts on tasks delegated_to localhost.
- Downtime module - A human-readable error message is now printed if there's an API error.

New Modules
-----------

- checkmk.general.contact_group - Manage contact groups in Checkmk (bulk version).

v0.11.0
=======

Major Changes
-------------

- Add host_group module.
- Add tag_group module.

Minor Changes
-------------

- Agent role - (Actually in v0.10.0) Fix authentication handling, where several tasks would fail, when using a secret.
- Agent role - Add support for CME.

New Modules
-----------

- checkmk.general.host_group - Manage host groups in Checkmk (bulk version).
- checkmk.general.tag_group - Manage tag_group within Checkmk

v0.10.0
=======

Major Changes
-------------

- Add rule module.

Bugfixes
--------

- Host module - Now correctly setting the default folder when getting the current host state.

Known Issues
------------

- Rule exports made with Checkmk API on server versions <2.1.0p10 will not import correctly.

New Modules
-----------

- checkmk.general.rule - Manage rules in Checkmk.

v0.9.0
======

Minor Changes
-------------

- Server role - Improve OS support detection and enhance prerequisites installation.

Bugfixes
--------

- Host module - Do not raise an error, if a host already exists, or on updating a host's attributes while the hosts stays in the same folder.
- Server role - Fix and enhance additional repository handling on RedHat derivatives.

v0.8.0
======

Minor Changes
-------------

- Activation module - Make certificate validation of the Checkmk server configurable.
- Agent role - Add a boolean for whether to validate the SSL certificate of the Checkmk server used to retrieve agent packages.
- Agent role - Enable forced agent installation, skipping all possible constraints, like downgrades.
- Agent role - Make Checkmk server port for API calls configurable. By default the ports 80 and 443 are used according to the configured protocol.
- Discovery module - Make certificate validation of the Checkmk server configurable.
- Downtime module - Make certificate validation of the Checkmk server configurable.
- Folder module - Make certificate validation of the Checkmk server configurable.
- Host module - Make certificate validation of the Checkmk server configurable.
- Server role - Fix setup file verification on Debian derivatives. Using gpg instead of dpkg-sig now.

v0.7.0
======

Release Summary
---------------

Lots of love for the agent role!

Minor Changes
-------------

- Agent role - Check for agent updater and controller binaries. Skip registration if respective binary is missing.
- Agent role - Host attributes can be fully customized now.
- Agent role - Label role. This enables skipping or running tasks exclusively. See the README for a detailed list.
- Server role - Label role. This enables skipping or running tasks exclusively. See the README for a detailed list.

Bugfixes
--------

- Activation module - Fix possible race condition. (#123).
- Activation module - Fix waiting for activation completion (#103).
- Agent role - Support CFE properly.
- Agent role - Support both normal and automation users properly.

v0.6.0
======

Release Summary
---------------

Introducing upgrade management for Checkmk sites!

Major Changes
-------------

- Server role - Add support for automatically updating Checkmk. Read the role's README for important information!

Bugfixes
--------

- Agent role - Fix SELinux handling on RedHat.
- Agent role - Fix firewall handling on RedHat.

v0.5.2
======

Bugfixes
--------

- Fix usage of 'checkmk_agent_host_name'variable. Some tasks had 'inventory_hostname' hardcoded, which is not the desired behavior. This is fixed now.
- Increase HTTP timeout for the discovery module, because the discovery can take some time depending on the discovered device.

v0.5.1
======

Bugfixes
--------

- Fix leakage of admin password in server role.
- Fix usage of 'automation_xxx' and 'checkmk_agent_xxx'. 'automation_xxx' variables can still be used for API authentication, but the behavior is more consistent now.

v0.5.0
======

Minor Changes
-------------

- Add support for RedHat/CentOS 7 and 8 and compatible distributions to server role.
- Enable agent role to automatically add hosts to Checkmk during agent installation.
- Enable firewall management of the host to allow instant access to the agent.
- Enable firewall management of the host to allow instant access to the web interface of the server.
- Introduce ansible linting for roles and fix findings.

Bugfixes
--------

- Handle hosts, where systemd version is below 220. It is now possible to automatically install xinetd in those cases. This has to be enabled explicitely.

v0.4.0
======

Minor Changes
-------------

- Initial release of the Checkmk server role.
- The agent role now supports installing baked agents. It will try to install the host-specific agent and fall back to the GENERIC agent.
- The agent role now supports registering hosts for automatic updates and TLS encryption.

Bugfixes
--------

- Improved the exception handling of the discovery module.

v0.3.3
======

Bugfixes
--------

- The host module can now handle the trailing slash in the folder path returned by the REST API.

v0.3.2
======

Minor Changes
-------------

- Add agent role. Currently supports the vanilla agent.

v0.2.2
======

Minor Changes
-------------

- The discovery module will now be more verbose in case of an API error and print the actual error message from the API.

v0.2.1
======

Minor Changes
-------------

- Add hint, that running the activation module is required only once and not per host.
- Clean up variable assignments in activation module.
- Clean up variable assignments in discovery module.
- Improve construction of headers and base_url variables in activation module.
- Improve construction of headers and base_url variables in discovery module.
- Introduce quick fix for handling of HTTP 500 errors in discovery module.

v0.2.0
======

Major Changes
-------------

- Add downtime module. Kudos to Oliver Gaida (https://github.com/ogaida)!

Minor Changes
-------------

- The way how the API URL is being created is now more consistent. Thus, users can now skip the trailing "/" in the "server_url" for all modules. Thanks to Jan Petto (https://github.com/Edgxxar)!

Known Issues
------------

- Discovery module is not feature complete yet.
- Downtime module is not fully idempotent yet. This affects service downtimes and deletions.
- This release is still in development and a heavy work in progress.
- We might extract the API call handling into a separate Python module.

New Modules
-----------

- checkmk.general.downtime - Manage downtimes in Checkmk.

v0.1.0
======

Major Changes
-------------

- First release to Ansible Galaxy.

Minor Changes
-------------

- Activation is now site aware.

Known Issues
------------

- Discovery is not feature complete yet.
- This release is still in development and a heavy work in progress.

v0.0.2
======

Major Changes
-------------

- Major overhaul of folder module.
- Major overhaul of host module.

Known Issues
------------

- Activation is not site aware yet. All sites will be activated.
- Discovery is not feature complete yet.
- This release is still in development and a heavy work in progress.

v0.0.1
======

Major Changes
-------------

- Add activation module.
- Add discovery module.
- Add folder module.
- Add host module.
- Initial creation of collection structure and layout.

Known Issues
------------

- Activation is not site aware yet. All sites will be activated.
- Discovery is not feature complete yet.
- This release is still in development and a heavy work in progress.

New Modules
-----------

- checkmk.general.activation - Activate changes in Checkmk.
- checkmk.general.discovery - discovery services in Checkmk.
- checkmk.general.folder - Manage folders in Checkmk.
- checkmk.general.host - Manage hosts in Checkmk.

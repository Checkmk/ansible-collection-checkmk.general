# Contributing

## Getting started

General information about setting up your Python environment, testing modules,
Ansible coding styles, and more can be found in the [Ansible Community Guide](
https://docs.ansible.com/ansible/latest/community/index.html).
See [Contributing to Ansible-maintained collections](https://docs.ansible.com/ansible/devel/community/contributing_maintained_collections.html#contributing-maintained-collections) for more details on how to contribute to collections in particular.

## A word of warning

While we want the community to engage in developing this collection,
be aware, that we also want to ensure a certain level of quality and scope.
Additionally, this is purely a side project of a few people, which means
the time available is limited. We will try to be as transparent as possible
about what we will include but do not feel discouraged, if an idea
or proposal gets rejected. Instead go on and create something yourself,
if you think your approach is viable! There is already a lot of great content
out there and we love seeing you add to that plethora!

## How to contribute

There are several ways in which you can contribute:

1. Submit an [issue](#Submitting-Issues).
2. Create a [pull request](#Pull-Requests).
3. Pick an [issue, which needs help](https://github.com/Checkmk/ansible-collection-checkmk.general/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22).

Everything helps, really!
Not only issues and code, but also documentation and
just spreading the word about this collection goes a long way!

### Submitting issues

If you encounter any bugs or have ideas for improvements feel free to open an [issue](https://github.com/Checkmk/ansible-collection-checkmk.general/issues?q=is%3Aissue+is%3Aopen+sort%3Aupdated-desc) or even better a [pull request](#Pull-Requests).
Use the existing templates, especially for bug reports, as that helps you
and us to gather the necessary information to tackle the issue efficiently.

### Pull requests

Open a [pull request](https://github.com/Checkmk/ansible-collection-checkmk.general/pulls?q=is%3Apr+is%3Aopen)
against the `devel` branch, if you have something to contribute. It does not matter, if that is
a cool new feature, a bug fix or documentation, we appreciate everything you want to contribute!
On pull request creation, checks will run and tell you, if your changes work with the collection.
If errors are detected, try to fix them and update your pull request accordingly.
If you need help, do ask for it.
After submitting a PR, follow the instructions to sign the [CLA](https://github.com/Checkmk/checkmk/blob/master/doc/cla/cla_readme.md) as asked by the bot.

### Changelog

When changing this collection, make sure to write a log of what you did.
To do so, create a `.yml` file in the folder `changelogs/fragments/`.
The name does not matter, as the changelog is compiled of all fragments
during build-time. For reference regarding the file format, take a look
at the file `changelogs/template.yml`.

### Documentation

Module documentation is compiled during a release and stored as `docs/module.rst`.
It also becomes available [in the Galaxy](https://galaxy.ansible.com/ui/repo/published/checkmk/general/docs/).
Use the inline documentation as seen in the existing modules when creating additional modules.

## Style guide

### Commit messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* The first line is a short title (limit to 72 characters or less)
* Write [good commit messages](https://chris.beams.io/posts/git-commit/)

### Plugins

In general, stick to Ansible coding best practices and look out for test gotchas.

**Module options**

There are different approaches to naming module options, depending on the nature of the module:

**Approach 1**: The module only interacts with one class of objects. For example the `host_group` module only ever interacts with host groups. Hence the module options should stay as simple as possible, e.g. use `name` instead of `host_group_name` for the name of the host group.

**Approach 2**: The module interacts with more than one class of objects. For example the `downtime` module can interact both with hosts and with services. Hence the module options need to be more precise than in *Approach 1*. For example use `host_name` and `service_description` instead of just `name`, as that would not make clear with which class of objects we are interacting.

**Aliases**

It is possible to implement an alias for a module option. This should be used rather carefully to not clutter the options. However, they can be an option, if one is uncertain how to name an option, or to deprecate an option, before actually removing it. If in doubt, feel free to ask for review in your PR.

### Roles and playbooks

The following are guidelines to keep in mind, when creating or changing roles and playbooks.
- Variables
    - Use snake case (`snake_case_variable`)
    - Name variables after their purpose.
        - `checkmk_server_foo` for a server role variable
        - `checkmk_agent_bar` for a agent role variable
        - `checkmk_var_bat` for general variables
    - Internal variables, not intended to be changed by a user should be prefixed with a double underscore (`__`).
- Tags
    - When tagging roles or playbooks, separate single words with dashes (`my-custom-tag`)

## Tests

We strive to provide the best possible quality with this collection, hence we have implemented tests, that verify different aspects of code quality.
We urge you to run the following tests locally as applicable, so the turnaround on your pull request is as low as possible.

If you are developing a plugin or module yourself, try to create unit and integration tests for them as well.
You can refer to existing tests as inspiration.

### Container runtime

We recommend [Podman](https://podman.io/) for running the tests locally. Our development
environment (see `Vagrantfile`) and the Molecule scenarios of our roles are built on it.
Podman runs rootless, so you do not need `sudo` or a privileged daemon.

Despite its name, the `--docker` option of `ansible-test` works with Podman as well:
`ansible-test` detects Podman automatically if Docker is not installed. If both are
installed, it prefers Docker, unless you set `ANSIBLE_TEST_PREFER_PODMAN=1`.

Docker works too and is what our CI uses. Keep in mind that by default, Docker requires
root privileges or membership in the `docker` group. If you run `ansible-test` with
`sudo`, you are working in another environment and might need to install the Python
requirements for Ansible there.

> **Note**: Rootless Podman limits the number of processes per container (`pids_limit = 2048`
> by default). The integration tests run a full Checkmk site inside a systemd container,
> which is then capped at about 300 tasks and fails with errors such as `Cannot fork` or
> `500 Internal Server Error`. Lift the limit in `~/.config/containers/containers.conf`:
>
>     [containers]
>     pids_limit = 0

### Sanity

[Ansible Sanity Tests](https://docs.ansible.com/ansible/latest/dev_guide/testing_sanity.html) enforce Ansible coding standards and requirements facilitating static code analysis. The `ansible-test` tool typically comes along with your Ansible installation.
We recommend using the `--docker` option (see [Container runtime](#container-runtime)), so you get the best results, as that uses a container image crafted and maintained by the Ansible project.

To run the tests locally, use the following command in the project root:

    uv run ansible-test sanity --docker

You can also run a subset by mentioning them as follows. See `ansible-test sanity --list-tests` for available tests. We strongly recommend to run all tests though.

    uv run ansible-test sanity $TEST_CASE --docker

### Integration

[Ansible Integration Tests](https://docs.ansible.com/ansible/latest/dev_guide/testing_integration.html) run test cases created by the maintainers of the respective modules, to ensure the collection actually does what is intended. The `ansible-test` tool typically comes along with your Ansible installation.
We strongly recommend using the `--docker` option (see [Container runtime](#container-runtime)), so you do not modify your local system with these tests.

To run all tests locally, use the following command in the project root:

    uv run ansible-test integration --docker

You can also run a subset by mentioning them as follows. See `tests/integration/targets` for potential test targets.

    uv run ansible-test integration $TEST_CASE --docker

### Unit

[Ansible Unit Tests](https://docs.ansible.com/ansible/latest/dev_guide/testing_units.html) run unit tests created by the maintainers of the respective modules, to ensure the code works as intended. The `ansible-test` tool typically comes along with your Ansible installation.
We strongly recommend using the `--docker` option (see [Container runtime](#container-runtime)), so you do not modify your local system with these tests.

To run all tests locally, use the following command in the project root:

    uv run ansible-test units --docker

You can also run a subset by mentioning them as follows. See `tests/unit/plugins` for potential test targets.

    uv run ansible-test units tests/unit/plugins/inventory/test_checkmk.py --docker

### Molecule

To test our roles, we use [Molecule](https://www.jeffgeerling.com/blog/2018/testing-your-ansible-roles-molecule) with the Podman driver, so Podman needs to be installed (see [Container runtime](#container-runtime)). Molecule is installed with the other development tools by `uv sync`. The tests are crafted by the maintainers of the respective role to reflect real world scenarios a role would be used in. To run the tests, you need to navigate to the role directory and choose a scenario. They are named after the supported Checkmk versions: `2.3`, `2.4` and `2.5`. The `default` scenario points to the newest one.

    cd roles/server/
    uv run molecule test -s 2.3
    uv run molecule test -s 2.4
    uv run molecule test -s 2.5

## Releasing this collection

Releasing this collection is automated using GitHub Actions.
Before running the action `Release Collection` against the `main` branch,
the following needs to be done:

1. Create a pull request from `devel` into `main` with the following naming scheme: `Release X.Y.Z`.
2. Choose and note which feature pull request you want to include in this release.
3. Check the GitHub Workflows for [EOL Ansible and Python versions and add new releases](https://docs.ansible.com/ansible/latest/reference_appendices/release_and_maintenance.html#ansible-core-support-matrix).
    The ansible-core test matrix is an explicit `include:` list in `_template-ans-int-test.yaml`, `_template-ans-unit-test.yaml` and `ansible-sanity-tests.yaml`.
    Each leg uses a compatible-release range like `ansible-core~=2.21.0`, so patch releases are picked up without changes.
    The integration and unit test templates list the same release lines as `ansible_versions` in `scripts/release.sh`, which feeds `SUPPORT.md`. This keeps the expensive tests light. Update them together when adding or dropping a release line, and keep the oldest line in line with `requires_ansible` in `meta/runtime.yml` (currently 2.16, for RHEL compatibility).
    The sanity workflow additionally covers every release line in between, because sanity runs are cheap. Extend its range whenever the oldest or newest line changes.
4. The following tasks are automated in `scripts/release.sh`. Feel free to use the script, but double-check the result!
    1. Update the collection version in `galaxy.yml` and `requirements.yml`. Look for the string `version:`.
    2. Check the integration and molecule tests for up-to-date Checkmk versions and update if necessary.
    3. Update the compatibility matrix in `SUPPORT.md` accordingly.
5. Double check `changelogs/fragments` if all changes have a changelog.
6. After all changes have been performed, merge them into the `main` branch.
7. Release the collection by running the action `Release Collection` against the `main` branch.
8. Merge the automatically created pull request into `devel` and then update the `main` branch from `devel`.

Some of these steps can already be checked and done with `scripts/release.sh`.
This is a work in progress and should be used carefully.
You should definitely check the resulting changes thoroughly before committing.

## Code of conduct

See [Code of Conduct](CODE_OF_CONDUCT.md).

## Forum

If you have questions, feedback and or simply no Github account feel free to
reach out to our awesome [Checkmk Forum (using the 'ansible' tag)](https://forum.checkmk.com/tag/ansible).

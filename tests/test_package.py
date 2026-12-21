from importlib.metadata import version

import tf_branch_deploy


def test_public_version_matches_installed_distribution() -> None:
    assert tf_branch_deploy.__version__ == version("tf-branch-deploy")

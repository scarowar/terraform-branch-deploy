"""
Terraform Branch Deploy - ChatOps for Terraform infrastructure.

This package provides a safe, deterministic way to deploy Terraform
infrastructure changes via GitHub pull request comments.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("tf-branch-deploy")
except PackageNotFoundError:
    __version__ = "unknown"

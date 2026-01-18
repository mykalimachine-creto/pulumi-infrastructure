"""A Google Cloud Python Pulumi program"""

import pulumi
from pulumi_gcp import storage
import json
import os

# Read inputs from environment variables (set by the IDP runner)
# In a real execution, these would be passed via Pulumi config or env vars
config = pulumi.Config()

# Get stack inputs
project_id = config.require("project_id")
bucket_name = config.require("bucket_name")
location = config.get("location") or "US"
storage_class = config.get("storage_class") or "STANDARD"
versioning_enabled = config.get_bool("versioning_enabled") or False
uniform_bucket_level_access = config.get_bool("uniform_bucket_level_access") or True
public_access_prevention = config.get("public_access_prevention") or "enforced"

# Create the Bucket
bucket = storage.Bucket(
    "bucket",
    project=project_id,
    name=bucket_name,
    location=location,
    storage_class=storage_class,
    versioning={
        "enabled": versioning_enabled
    },
    uniform_bucket_level_access=uniform_bucket_level_access,
    public_access_prevention=public_access_prevention,
    force_destroy=True,  # Allow deleting bucket even if it contains objects (be careful!)
    labels={
        "managed-by": "nexus-idp",
        "env": pulumi.get_stack()
    }
)

# Export outputs
pulumi.export("bucket_name", bucket.name)
pulumi.export("bucket_url", bucket.url)
pulumi.export("bucket_self_link", bucket.self_link)

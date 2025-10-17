# tutor_customxblock/plugin.py
import os
import glob
from tutor import hooks

# Define the directory within the plugin where XBlock source code will be stored
XBLOCK_SOURCE_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "xblock_source"
)

@hooks.Filters.ENV_PATCHES.add_item
def _add_xblock_to_requirements(patches, app_name):
    """
    This function adds the custom XBlock to the Docker image's requirements
    by copying its source and adding it to the pip install command.
    """
    if app_name not in ("openedx", "openedx-dev"):
        return patches

    # Find the first subdirectory in xblock_source, assuming it's the XBlock
    # You might need to adjust this if you have multiple XBlocks or a different structure
    xblock_subdirs = [d for d in os.listdir(XBLOCK_SOURCE_DIR) if os.path.isdir(os.path.join(XBLOCK_SOURCE_DIR, d)) and d != '__pycache__']
    if not xblock_subdirs:
        print(f"Tutor CustomXBlock Plugin: No XBlock source found in {XBLOCK_SOURCE_DIR}. Skipping installation.")
        return patches

    # For simplicity, this example assumes the first subdirectory is your XBlock's root
    # If you have multiple XBlocks, you'll need to loop or specify them
    xblock_name = xblock_subdirs[0]
    xblock_local_path_in_plugin = os.path.join("xblock_source", xblock_name)
    xblock_image_path = os.path.join("/tmp", xblock_name + "_src") # Path inside the Docker image

    # 1. Add a patch to copy the XBlock source into the Docker image
    # The source path is relative to the plugin's root directory
    # The target path is an absolute path within the Docker image
    copy_patch_name = f"customxblock-copy-{xblock_name}"
    copy_instruction = f"COPY ./{xblock_local_path_in_plugin} {xblock_image_path}"
    patches[copy_patch_name] = (
        "openedx-dockerfile-post-python-requirements", # A hook point in the Dockerfile
        copy_instruction
    )

    # 2. Add a patch to install the XBlock using pip from its location in the image
    install_patch_name = f"customxblock-install-{xblock_name}"
    # Ensure we install it *after* it's copied
    # We target a later hook or ensure the Dockerfile layer for installation comes after the COPY layer.
    # For Tutor v19, 'openedx-dockerfile-post-python-requirements' is a good spot for COPY,
    # and 'openedx-dockerfile-post-npm-installation' or a custom private requirements file is good for pip install.
    # A simpler way is to add it to a private requirements file that Tutor processes.

    # Let's add it to private requirements, which Tutor handles correctly.
    # This assumes your XBlock has a setup.py and can be installed with pip.
    private_requirements_entry = f"{xblock_image_path}"

    # We'll add this to the 'requirements/private.txt' within the image.
    # Tutor automatically processes this file.
    # To do this, we need to patch the 'openedx-settings-common' to inject the requirement
    # or, more directly, patch the Dockerfile to echo it into private.txt.

    # A more robust way for Tutor v19+ is to add it to the python requirements build arg.
    # However, for local file paths, we must ensure the COPY happens first.
    # The safest is to add a RUN instruction to pip install it directly.

    install_instruction = f"RUN pip install {xblock_image_path}"
    patches[install_patch_name] = (
        # This hook should run after the COPY instruction's hook
        # Using a slightly later standard hook point or ensuring alphabetical order of patch names if they share a hook point
        # and Tutor processes them in that order (this is not guaranteed, rely on distinct hook points if possible).
        # Let's use a hook that's generally after file copies related to python requirements.
        "openedx-dockerfile-post-npm-installation", # Or another suitable later hook
        install_instruction
    )
    print(f"Tutor CustomXBlock Plugin: Configured to install XBlock from {xblock_image_path}")

    return patches

# You can add more hooks here for other functionalities, like adding settings.

@hooks.Filters.CONFIG_DEFAULTS.add_item
def _add_config_defaults(defaults):
    """
    Add default configuration settings for this plugin.
    """
    defaults["CUSTOMXBLOCK_ENABLED"] = {"value": False, "type": "bool"}
    defaults["CUSTOMXBLOCK_XBLOCK_NAME"] = {"value": "myxblock", "type": "string"} # Example
    return defaults

# Example of how to add settings to lms.env.json and cms.env.json
# @hooks.Filters.SETTINGS_LMS_COMMON.add_item
# @hooks.Filters.SETTINGS_CMS_COMMON.add_item
# def _add_xblock_settings(settings, config):
#     if config.get("CUSTOMXBLOCK_ENABLED"):
#         # Example: If your XBlock needs specific settings
#         # settings["MY_XBLOCK_SETTING"] = "some_value"
#         pass # Add your XBlock specific settings here if needed
#     return settings

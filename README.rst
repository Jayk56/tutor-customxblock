My Custom XBlock Plugin
=========================

This plugin installs my custom XBlock into Open edX.

**Instructions for Use:**

1.  Place your XBlock's source code (the entire directory, e.g., `myxblock`) into the `tutor-customxblock/tutor_customxblock/xblock_source/` directory.
    For example, if your XBlock is named `myxblock`, the structure should be:
    `tutor-customxblock/tutor_customxblock/xblock_source/myxblock/... (all your xblock files) ...`

2.  Install this plugin:
    `pip install -e ./tutor-customxblock`

3.  Enable the plugin:
    `tutor plugins enable customxblock`

4.  Rebuild the Open edX image:
    `tutor images build openedx`

5.  (Re)start your platform:
    `tutor local start -d` or `tutor dev start -d`

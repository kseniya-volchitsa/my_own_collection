#!/usr/bin/python

# Copyright: (c) 2026, Kseniya Volchitsa <example@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Create a text file on the remote host

version_added: "1.0.0"

description:
    - This module creates a text file on the remote host at the path specified in the C(path) parameter,
      with content specified in the C(content) parameter.

options:
    path:
        description: Path to the file to create.
        required: true
        type: str
    content:
        description: Content to write to the file.
        required: true
        type: str

author:
    - Kseniya Volchitsa (@kseniya_volchitsa)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_namespace.my_own_collection.my_own_module:
    path: /tmp/test.txt
    content: "hello world"
'''

RETURN = r'''
path:
    description: Path to the file that was created.
    type: str
    returned: always
    sample: '/tmp/test.txt'
content:
    description: Content that was written to the file.
    type: str
    returned: always
    sample: 'hello world'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(
        changed=False,
        path='',
        content='',
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path
    result['content'] = content

    if module.check_mode:
        module.exit_json(**result)

    parent = os.path.dirname(path)
    if parent and not os.path.exists(parent):
        os.makedirs(parent, exist_ok=True)

    if os.path.exists(path):
        with open(path, 'r') as f:
            existing = f.read()
        if existing == content:
            result['changed'] = False
            module.exit_json(**result)

    with open(path, 'w') as f:
        f.write(content)

    result['changed'] = True
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()

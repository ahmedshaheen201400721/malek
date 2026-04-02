# -*- coding: utf-8 -*-
"""
Security groups for malek module

This file defines all security groups for the malek module.
Groups are synced to the database using the sync_groups management command.
"""

GROUPS = [
    {
        'name': 'Malek Users',
        'technical_name': 'malek.users',
        'category': 'Malek',
        'description': 'Access malek module',
    },
    {
        'name': 'Malek Admins',
        'technical_name': 'malek.admins',
        'category': 'Malek',
        'implied_groups': ['malek.users'],
        'description': 'Manage all malek module',
    }
]

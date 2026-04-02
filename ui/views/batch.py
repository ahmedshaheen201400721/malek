from django.utils.translation import gettext as _

partner_form_malek_batch = {
    "key": "partner_form_malek_batch",
    "name": "Partner Form - Malek Batch",
    "model": "base.partner",
    "view_type": "form",
    "priority": 21,
    "inherit_mode": "extension",
    "inherit_id": "base_partner_form_view",
    "module": "contacts",
    "inheritance_operations": [
        {
            "operation": "after",
            "target": "field[name=email]",
            "content": {
                "name": "assigned_to",
                "string": _("Assigned To"),
                "widget": "relation",
                "required": False,
                "readonly": False,
            }
        }
    ]
}

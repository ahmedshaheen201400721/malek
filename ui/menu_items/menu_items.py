from django.utils.translation import gettext as _


menu_dict = {
    "append_trips_action_omnichannel": {
        "_inherit": "chat_main_menu_omnichannel",
        "inheritance_operations": [
            {
                "operation": "remove",
                "target": "actions",
                "match": {"name": "get_full_contacts"}
            },
            {
                "operation": "remove",
                "target": "actions",
                "match": {"name": "get_sales_orders"}
            },
            {
                "operation": "remove",
                "target": "actions",
                "match": {"name": "get_products_list"}
            },
        ]
    },
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "show_catalog",
            "description": "Muestra el catálogo de productos",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "recommend_product",
            "description": "Recomienda productos",
            "parameters": {
                "type": "object",
                "properties": {
                    "event_type": {
                        "type": "string"
                    }
                },
                "required": ["event_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "quote_order",
            "description": "Cotiza productos",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {
                        "type": "string"
                    }
                },
                "required": ["product_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_order",
            "description": "Crea pedidos",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer": {
                        "type": "string"
                    },
                    "product": {
                        "type": "string"
                    },
                    "quantity": {
                        "type": "integer"
                    }
                },
                "required": ["customer", "product", "quantity"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_orders",
            "description": "Lista pedidos",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "complete_order",
            "description": "Completa pedidos",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "integer"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "answer_faq",
            "description": "Responde preguntas frecuentes",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string"
                    }
                },
                "required": ["question"]
            }
        }
    }
]
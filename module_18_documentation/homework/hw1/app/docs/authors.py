authors_spec = {
    "tags": ["authors"],
    "definitions": {
        "Author": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "Unique identifier for the author",
                },
                "name": {"type": "string", "description": "Full name of the author"},
                "birth_date": {
                    "type": "string",
                    "format": "date",
                    "description": "Author's birth date in YYYY-MM-DD format",
                },
            },
            "required": ["name", "birth_date"],
        }
    },
    "paths": {
        "/api/authors": {
            "get": {
                "summary": "Get all authors",
                "description": "Retrieve a list of all authors",
                "responses": {
                    "200": {
                        "description": "Successful operation",
                        "schema": {
                            "type": "array",
                            "items": {"$ref": "#/definitions/Author"},
                        },
                    }
                },
            },
            "post": {
                "summary": "Create a new author",
                "description": "Add a new author to the collection",
                "parameters": [
                    {
                        "name": "body",
                        "in": "body",
                        "required": True,
                        "schema": {"$ref": "#/definitions/Author"},
                    }
                ],
                "responses": {
                    "201": {
                        "description": "Author created successfully",
                        "schema": {"$ref": "#/definitions/Author"},
                    },
                    "400": {"description": "Invalid input data"},
                },
            },
        },
        "/api/authors/{id}": {
            "get": {
                "summary": "Get author by ID",
                "description": "Retrieve a specific author by their ID",
                "parameters": [
                    {
                        "name": "id",
                        "in": "path",
                        "type": "integer",
                        "required": True,
                        "description": "ID of the author to retrieve",
                    }
                ],
                "responses": {
                    "200": {
                        "description": "Successful operation",
                        "schema": {"$ref": "#/definitions/Author"},
                    },
                    "404": {"description": "Author not found"},
                },
            },
            "delete": {
                "summary": "Delete author by ID",
                "description": "Remove a specific author from the collection",
                "parameters": [
                    {
                        "name": "id",
                        "in": "path",
                        "type": "integer",
                        "required": True,
                        "description": "ID of the author to delete",
                    }
                ],
                "responses": {
                    "204": {"description": "Author deleted successfully"},
                    "404": {"description": "Author not found"},
                },
            },
        },
    },
}

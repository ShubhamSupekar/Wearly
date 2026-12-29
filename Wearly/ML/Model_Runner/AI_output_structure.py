Face_Analysis_Prompt_Output = {
    "type": "object",
    "properties": {
        "face_colour_analysis": {
            "type": "object",
            "properties": {
                "observed_skin_colour": {"type": "string"},
                "skin_depth_description": {"type": "string"},
                "undertone_description": {"type": "string"},
                "skin_colour_variations": {"type": "string"},
                "lighting_and_image_limitations": {"type": "string"}
            },
            "required": [
                "observed_skin_colour",
                "skin_depth_description",
                "undertone_description",
                "skin_colour_variations",
                "lighting_and_image_limitations"
            ],
            "additionalProperties": False
        },

        "beard_analysis": {
            "type": "object",
            "properties": {
                "beard_presence": {"type": "string"},
                "beard_style_and_length": {"type": "string"},
                "beard_density_and_coverage": {"type": "string"},
                "mustache_description": {"type": "string"},
                "facial_hair_distribution": {"type": "string"},
                "effect_on_jawline": {"type": "string"}
            },
            "required": [
                "beard_presence",
                "beard_style_and_length",
                "beard_density_and_coverage",
                "mustache_description",
                "facial_hair_distribution",
                "effect_on_jawline"
            ],
            "additionalProperties": False
        },

        "jawline_analysis": {
            "type": "object",
            "properties": {
                "jawline_shape_and_structure": {"type": "string"},
                "jawline_definition": {"type": "string"},
                "chin_description": {"type": "string"},
                "facial_symmetry": {"type": "string"},
                "visible_proportions": {"type": "string"}
            },
            "required": [
                "jawline_shape_and_structure",
                "jawline_definition",
                "chin_description",
                "facial_symmetry",
                "visible_proportions"
            ],
            "additionalProperties": False
        },

        "face_shape_analysis": {
            "type": "object",
            "properties": {
                "overall_face_shape": {"type": "string"},
                "forehead_description": {"type": "string"},
                "cheekbone_description": {"type": "string"},
                "facial_length_and_width": {"type": "string"},
                "facial_proportions": {"type": "string"}
            },
            "required": [
                "overall_face_shape",
                "forehead_description",
                "cheekbone_description",
                "facial_length_and_width",
                "facial_proportions"
            ],
            "additionalProperties": False
        },

        "other_facial_details": {
            "type": "object",
            "properties": {
                "skin_characteristics": {"type": "string"},
                "visible_pigmentation_and_redness": {"type": "string"},
                "under_eye_appearance": {"type": "string"},
                "eyebrow_description": {"type": "string"},
                "hair_colour_near_face": {"type": "string"},
                "other_noticeable_features": {"type": "string"}
            },
            "required": [
                "skin_characteristics",
                "visible_pigmentation_and_redness",
                "under_eye_appearance",
                "eyebrow_description",
                "hair_colour_near_face",
                "other_noticeable_features"
            ],
            "additionalProperties": False
        }
    },

    "required": [
        "face_colour_analysis",
        "beard_analysis",
        "jawline_analysis",
        "face_shape_analysis",
        "other_facial_details"
    ],

    "additionalProperties": False
}
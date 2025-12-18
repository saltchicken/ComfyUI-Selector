import torch


# This allows the node to accept ANY input type (Image, Latent, String, etc.)
class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False


# Instance of the wildcard type
any_type = AnyType("*")


class SimpleSelectorNode:
    """
    A custom node that lets you input up to 5 items and select one to output
    based on an integer index.
    """

    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "select_index": (
                    "INT",
                    {"default": 1, "min": 1, "max": 5, "step": 1, "display": "number"},
                ),
            },
            "optional": {
                # Users can connect as few or as many as they need.
                "input_1": (any_type,),
                "input_2": (any_type,),
                "input_3": (any_type,),
                "input_4": (any_type,),
                "input_5": (any_type,),
            },
        }

    RETURN_TYPES = (any_type,)
    RETURN_NAMES = ("selected_output",)

    FUNCTION = "select_route"
    CATEGORY = "utils/custom"

    def select_route(
        self,
        select_index,
        input_1=None,
        input_2=None,
        input_3=None,
        input_4=None,
        input_5=None,
    ):
        # Note: ComfyUI passes 'None' for unconnected optional inputs
        all_inputs = [input_1, input_2, input_3, input_4, input_5]

        if select_index < 1 or select_index > len(all_inputs):
            print(f"Error: Selection {select_index} is out of bounds.")
            return (None,)

        selected_item = all_inputs[select_index - 1]

        # Debug print to console so you know what happened
        print(f"SimpleSelector: Routing Input {select_index}")

        return (selected_item,)


# This dictionary maps the class to ComfyUI so it can load it
NODE_CLASS_MAPPINGS = {"SimpleSelectorNode": SimpleSelectorNode}

# This dictionary gives the node a readable title in the UI
NODE_DISPLAY_NAME_MAPPINGS = {"SimpleSelectorNode": "Simple Selector (1-5)"}


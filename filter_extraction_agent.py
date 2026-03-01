# Filter Extraction and Dialogue Management Agent

class FilterExtractionAgent:
    def __init__(self, filters=None):
        if filters is None:
            filters = []
        self.filters = filters

    def add_filter(self, filter_item):
        self.filters.append(filter_item)

    def apply_filters(self, data):
        for filter_item in self.filters:
            data = filter_item(data)
        return data

class DialogueManagementAgent:
    def __init__(self, filter_agent: FilterExtractionAgent):
        self.filter_agent = filter_agent

    def process_dialogue(self, user_input):
        # Apply filters to the user input
        filtered_input = self.filter_agent.apply_filters(user_input)
        # Dialogue management logic goes here
        response = self.generate_response(filtered_input)
        return response

    def generate_response(self, filtered_input):
        # Placeholder response generation logic
        return f'Response based on: {filtered_input}'

# Example usage
if __name__ == '__main__':
    filters = [lambda x: x.lower(), lambda x: x.replace('badword', '')]
    filter_agent = FilterExtractionAgent(filters)
    dialogue_agent = DialogueManagementAgent(filter_agent)
    user_input = 'Here is some User Input with a BadWord!'
    response = dialogue_agent.process_dialogue(user_input)
    print(response)
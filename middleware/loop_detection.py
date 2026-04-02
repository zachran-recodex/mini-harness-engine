class LoopDetectionMiddleware:
    def __init__(self, max_edits=3):
        self.file_edit_counts = {}
        self.max_edits = max_edits

    async def process_tool_call(self, tool_call, engine):
        if tool_call.name == "edit_file":
            path = tool_call.args.get("path")
            self.file_edit_counts[path] = self.file_edit_counts.get(path, 0) + 1
            
            # If AI edits the same file too often, give a warning
            if self.file_edit_counts[path] >= self.max_edits:
                engine.messages.append({
                    "role": "system", 
                    "content": f"Warning: You have edited {path} {self.max_edits} times. Please stop looping and rethink your strategy."
                })
